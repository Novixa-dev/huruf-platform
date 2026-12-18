<?php

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

it('renders an unknown endpoint as problem+json in Arabic', function () {
    $this->getJson('/api/v1/nope')
        ->assertNotFound()
        ->assertHeader('Content-Type', 'application/problem+json')
        ->assertExactJson([
            'type' => 'https://huruf.app/problems/http.not_found',
            'title' => 'غير موجود',
            'status' => 404,
            'detail' => 'المورد المطلوب غير موجود.',
            'code' => 'http.not_found',
        ]);
});

it('answers problem+json even when the client does not ask for JSON', function () {
    $this->get('/api/v1/nope')->assertNotFound()->assertHeader('Content-Type', 'application/problem+json');
});

it('includes field errors when validation fails', function () {
    Route::post('/api/v1/_probe', fn (Request $request) => $request->validate(['email' => 'required']));

    $this->postJson('/api/v1/_probe')
        ->assertUnprocessable()
        ->assertJson(['code' => 'http.validation_failed', 'status' => 422])
        ->assertJsonStructure(['errors' => ['email']]);
});

it('requires authentication on protected endpoints', function () {
    Route::middleware('auth:sanctum')->get('/api/v1/_private', fn () => 'private');

    $this->getJson('/api/v1/_private')->assertUnauthorized()->assertJson(['code' => 'http.unauthenticated']);
});

it('hides the cause of a server error', function () {
    config(['app.debug' => false]);
    Route::get('/api/v1/_boom', fn () => throw new RuntimeException('secret detail'));

    $response = $this->getJson('/api/v1/_boom')->assertInternalServerError()->assertJson(['code' => 'http.server_error']);

    expect($response->getContent())->not->toContain('secret detail');
});

it('leaves responses thrown on purpose untouched', function () {
    Route::get('/api/v1/_response', fn () => abort(response()->json(['ok' => true], 409)));

    $this->getJson('/api/v1/_response')->assertConflict()->assertExactJson(['ok' => true]);
});
