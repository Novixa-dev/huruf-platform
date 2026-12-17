<?php

it('builds https links and cookies behind the TLS proxy', function () {
    $this->withServerVariables(['REMOTE_ADDR' => '172.20.0.5'])
        ->withHeaders(['X-Forwarded-Proto' => 'https', 'X-Forwarded-Host' => 'huruf-platform.novixa.dev', 'X-Forwarded-Port' => '443'])
        ->get('/admin')
        ->assertRedirect('https://huruf-platform.novixa.dev/admin/login');
});
