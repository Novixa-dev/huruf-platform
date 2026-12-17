<?php

namespace App\Http\Controllers\Api\V1;

use Illuminate\Http\JsonResponse;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Redis;
use Throwable;

/** Readiness of the API's dependencies. Says which one failed, never why: the route is public. */
final class HealthController
{
    public function __invoke(): JsonResponse
    {
        $checks = [
            'database' => $this->check(fn () => DB::select('select 1')),
            'redis' => $this->check(fn () => Redis::connection()->command('ping')),
            'meilisearch' => $this->check(
                fn () => Http::timeout(3)->get(config()->string('scout.meilisearch.host').'/health')->throw(),
            ),
        ];
        $healthy = ! in_array('failed', $checks, true);

        return new JsonResponse(
            ['status' => $healthy ? 'ok' : 'unavailable', 'checks' => $checks],
            $healthy ? 200 : 503,
            ['Cache-Control' => 'no-store, private'],
        );
    }

    private function check(callable $probe): string
    {
        try {
            $probe();

            return 'ok';
        } catch (Throwable $e) {
            report($e);

            return 'failed';
        }
    }
}
