<?php

use App\Models\User;

it('renders the admin login page in Arabic, right to left', function () {
    $this->get('/admin/login')
        ->assertOk()
        ->assertSee('lang="ar"', escape: false)
        ->assertSee('dir="rtl"', escape: false)
        ->assertSee('حروف');
});

it('sends guests to the login page', function () {
    $this->get('/admin')->assertRedirect('/admin/login');
});

it('keeps everyone out of the panel until staff roles exist', function () {
    $this->actingAs(User::factory()->create())->get('/admin')->assertForbidden();
});
