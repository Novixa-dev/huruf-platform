<?php

it('keeps the queue dashboard closed until staff roles exist', function () {
    $this->get('/horizon')->assertForbidden();
});

it('runs workers in every environment we deploy', function (string $environment) {
    expect(config("horizon.environments.{$environment}"))->not->toBeEmpty();
})->with(['local', 'staging', 'production']);
