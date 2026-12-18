#!/usr/bin/env bash
# Releases Huruf on the shared Novixa VPS. Run by .github/workflows/deploy.yml, which uploads this
# script, docker-compose.yml, .env.example and the nginx block to /opt/huruf-platform/incoming.
#
# Usage: remote-deploy.sh sha-1a2b3c4   (both images must already be loaded on the server)
#
# The server also hosts mailcow and other sites. This script only touches things named
# huruf-platform*, plus one network line in mailcow's override file. nginx is tested, then
# reloaded; no container of another project is ever restarted.
set -euo pipefail

TAG="${1:?usage: remote-deploy.sh <image tag>}"
DOMAIN=huruf-platform.novixa.dev
NAME=huruf-platform
NET=huruf-platform-edge
APP_DIR="${APP_DIR:-/opt/huruf-platform}"
MAILCOW_DIR="${MAILCOW_DIR:-/opt/mailcow-dockerized}"
CONF_DIR="$MAILCOW_DIR/data/conf/nginx"
SITE_CONF="$CONF_DIR/$NAME.conf"
IN="$APP_DIR/incoming"
MIN_FREE_MB="${MIN_FREE_MB:-5000}"     # first deploy: the stack's limits add up to about 4.8 GB
MIN_DISK_MB="${MIN_DISK_MB:-10000}"   # left free once this release is in place

die() { echo "✗ $*" >&2; exit 1; }

echo "▶ 1/7 Checks (only Huruf's own unused images may be removed)"
[[ "$TAG" =~ ^sha-[0-9a-f]{7,40}$ ]] || die "tag must look like sha-1a2b3c4"
for image in web api; do
  docker image inspect "$NAME-$image:$TAG" >/dev/null 2>&1 || die "image $NAME-$image:$TAG is not on the server"
done
[ -d "$CONF_DIR" ] || die "mailcow nginx folder not found: $CONF_DIR"
NGX="$(docker ps -q --filter label=com.docker.compose.service=nginx-mailcow | head -n 1)"
[ -n "$NGX" ] || die "mailcow's nginx container is not running"
docker exec "$NGX" nginx -t >/dev/null 2>&1 || die "mailcow's nginx config is already invalid; not deploying on top of it"
others="$(grep -lF "$DOMAIN" "$CONF_DIR"/*.conf 2>/dev/null | grep -vxF "$SITE_CONF" || true)"
[ -z "$others" ] || die "$DOMAIN is already declared in: $others"
# Huruf keeps only the release that runs and the one being deployed: older images of its own
# (e.g. shipped by a run that stopped here) would otherwise count against the disk floor.
RUNNING_TAG="$(sed -n 's/^APP_TAG=//p' "$APP_DIR/.env" 2>/dev/null | tail -n 1 || true)"
prune_own_images() {  # keep: the tags given as arguments
  local image tag
  for image in web api; do
    docker image ls "$NAME-$image" --format '{{.Tag}}' | while read -r tag; do
      [[ " $* " == *" $tag "* ]] || docker rmi "$NAME-$image:$tag" >/dev/null 2>&1 || true
    done
  done
}
prune_own_images "$TAG" "$RUNNING_TAG"
disk_mb="$(df -Pm "$APP_DIR" | awk 'NR==2 {print $4}')"
[ "$disk_mb" -ge "$MIN_DISK_MB" ] || die "only $disk_mb MB of disk free, $MIN_DISK_MB needed"
if ! docker inspect "$NAME-api" >/dev/null 2>&1; then
  free_mb="$(awk '/^MemAvailable:/ {print int($2/1024)}' /proc/meminfo)"
  [ "$free_mb" -ge "$MIN_FREE_MB" ] || die "only $free_mb MB of memory available, $MIN_FREE_MB needed to leave the other sites untouched"
fi

cd "$APP_DIR"
mkdir -p backups

echo "▶ 2/7 .env (secrets are created once and kept)"
umask 077
if [ ! -f .env ]; then
  # A lost .env with a surviving database would lock the data behind an unknown password.
  if docker volume inspect "${NAME}_pgdata" >/dev/null 2>&1; then
    die ".env is missing but the database volume exists; restore $APP_DIR/.env first"
  fi
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in
      *=GENERATE_APP_KEY) echo "${line%%=*}=base64:$(openssl rand -base64 32)" ;;
      *=GENERATE_HEX) echo "${line%%=*}=$(openssl rand -hex 32)" ;;
      *) printf '%s\n' "$line" ;;
    esac
  done < "$IN/.env.example" > .env.new
  mv .env.new .env
  echo "  created; fill in storage and mail later in $APP_DIR/.env"
fi
PREV_TAG="$(sed -n 's/^APP_TAG=//p' .env | tail -n 1)"
set_tag() {
  { grep -v '^APP_TAG=' .env || true; echo "APP_TAG=$1"; } > .env.new
  mv .env.new .env
}
# Kept for a rollback: the old version runs with the compose file it was released with.
[ ! -f docker-compose.yml ] || cp docker-compose.yml backups/docker-compose.previous.yml
cp "$IN/docker-compose.yml" docker-compose.yml

rollback() {
  trap - ERR
  echo "✗ release failed" >&2
  docker compose ps -a || true
  docker compose logs --tail 60 api web || true
  if [ -n "$PREV_TAG" ] && [ "$PREV_TAG" != "$TAG" ]; then
    echo "↩ going back to $PREV_TAG (the database keeps the new migrations)"
    [ ! -f backups/docker-compose.previous.yml ] || cp backups/docker-compose.previous.yml docker-compose.yml
    set_tag "$PREV_TAG"
    if docker compose up -d --wait --wait-timeout 300; then echo "✓ back on $PREV_TAG"; else echo "✗ $PREV_TAG is unhealthy too"; fi
  else
    # First release: leave nothing half-started. Volumes are kept.
    set_tag ""
    APP_TAG=none docker compose down || true
  fi
  exit 1
}
trap rollback ERR
set_tag "$TAG"

echo "▶ 3/7 Network (attached to mailcow's nginx without a restart)"
docker network inspect "$NET" >/dev/null 2>&1 || docker network create "$NET" >/dev/null
if ! docker inspect "$NGX" -f '{{range $k, $v := .NetworkSettings.Networks}}{{println $k}}{{end}}' | grep -qx "$NET"; then
  docker network connect "$NET" "$NGX"
fi
# Keep the link when mailcow is updated or recreated, like the other Novixa sites. The edit is
# validated, and the original file comes back if anything looks off.
OVR="$MAILCOW_DIR/docker-compose.override.yml"
if [ -f "$OVR" ] && ! grep -q "^      $NET: {}$" "$OVR"; then
  if grep -q '^  nginx-mailcow:$' "$OVR" && [ "$(grep -E '^[a-z]' "$OVR" | tail -n 1)" = "networks:" ]; then
    BAK="$OVR.bak.$(date +%Y%m%d%H%M%S)"
    cp -p "$OVR" "$BAK"
    sed -i "/^  nginx-mailcow:\$/,/^    networks:\$/{s/^    networks:\$/&\n      $NET: {}/}" "$OVR"
    [ -z "$(tail -c 1 "$OVR")" ] || echo >> "$OVR"
    printf '  %s:\n    external: true\n' "$NET" >> "$OVR"
    if grep -q "^      $NET: {}$" "$OVR" && (cd "$MAILCOW_DIR" && docker compose config 2>/dev/null) | grep -q "$NET"; then
      echo "  saved in mailcow's override (backup: $BAK)"
    else
      cp -p "$BAK" "$OVR"
      echo "::warning::could not save $NET in $OVR (file restored); deploy again after a mailcow update"
    fi
  else
    echo "::warning::$OVR has an unexpected layout; $NET is connected live only"
  fi
fi

echo "▶ 4/7 Datastores, backup, migrations"
docker compose up -d --wait --wait-timeout 180 db redis meilisearch
if [ -n "$PREV_TAG" ]; then
  dump="backups/db-$(date +%Y%m%d-%H%M%S)-before-$TAG.dump"
  # shellcheck disable=SC2016 # expanded inside the container
  docker compose exec -T db sh -c 'pg_dump -Fc -U "$POSTGRES_USER" "$POSTGRES_DB"' > "$dump"
  echo "  saved $dump"
  find backups -name 'db-*.dump' | sort -r | tail -n +11 | xargs -r rm -f
fi
docker compose run --rm -T migrate < /dev/null

echo "▶ 5/7 Start $TAG (previous: ${PREV_TAG:-none})"
docker compose up -d --wait --wait-timeout 300 --remove-orphans
trap - ERR
echo "✓ all containers are healthy"

echo "▶ 6/7 Site block in mailcow's nginx"
umask 022
if [ ! -f "$CONF_DIR/$NAME/origin.pem" ]; then
  for src in easy-visa hrc-center aqar-landing pizza-house; do
    cert="$CONF_DIR/$src/origin.pem"
    if [ -f "$cert" ] && openssl x509 -in "$cert" -noout -ext subjectAltName | grep -qF '*.novixa.dev'; then
      mkdir -p "$CONF_DIR/$NAME"
      cp -p "$CONF_DIR/$src/origin.key" "$cert" "$CONF_DIR/$NAME/"
      echo "  origin certificate copied from $src"
      break
    fi
  done
  [ -f "$CONF_DIR/$NAME/origin.pem" ] || die "no *.novixa.dev origin certificate found to copy"
fi
if ! cmp -s "$IN/$NAME.mailcow.conf" "$SITE_CONF"; then
  [ ! -f "$SITE_CONF" ] || cp -p "$SITE_CONF" backups/nginx.previous.conf
  had_conf="$([ -f "$SITE_CONF" ] && echo yes || echo no)"
  cp "$IN/$NAME.mailcow.conf" "$SITE_CONF"
  if docker exec "$NGX" nginx -t; then
    docker exec "$NGX" nginx -s reload
  else
    if [ "$had_conf" = yes ]; then cp -p backups/nginx.previous.conf "$SITE_CONF"; else rm -f "$SITE_CONF"; fi
    die "nginx rejected the site block; the previous state is restored and nothing was reloaded"
  fi
fi

echo "▶ 7/7 Check through nginx and tidy up"
sleep 2
for path in / /api/v1/health /admin/login; do
  curl -fsS -k -o /dev/null --max-time 60 --resolve "$DOMAIN:443:127.0.0.1" "https://$DOMAIN$path" || die "https://$DOMAIN$path does not answer through nginx"
done
# Keep this release and the previous one (to go back with the workflow's `tag`).
prune_own_images "$TAG" "$PREV_TAG"
rm -rf "$IN"
echo "✓ $TAG is live on https://$DOMAIN"
