<?php

use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Redis;

beforeEach(function () {
    config(['scout.meilisearch.host' => 'http://meilisearch.test', 'scout.meilisearch.key' => 'secret-key']);
    Http::preventStrayRequests();
});

it('reports every dependency as ready', function () {
    Redis::shouldReceive('connection->command')->andReturn(true);
    Http::fake(['meilisearch.test/health' => Http::response(['status' => 'available'])]);

    $this->getJson('/api/v1/health')
        ->assertOk()
        ->assertExactJson(['status' => 'ok', 'checks' => ['database' => 'ok', 'redis' => 'ok', 'meilisearch' => 'ok']])
        ->assertHeader('Cache-Control', 'no-store, private');
});

it('answers 503 and names the failing dependency without leaking details', function () {
    Redis::shouldReceive('connection->command')->andThrow(new RuntimeException('redis password=hunter2'));
    Http::fake(['meilisearch.test/health' => Http::response(status: 500)]);

    $response = $this->getJson('/api/v1/health')
        ->assertServiceUnavailable()
        ->assertJson(['status' => 'unavailable', 'checks' => ['database' => 'ok', 'redis' => 'failed', 'meilisearch' => 'failed']]);

    expect($response->getContent())->not->toContain('hunter2', 'secret-key', 'meilisearch.test');
});
