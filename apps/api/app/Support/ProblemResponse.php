<?php

namespace App\Support;

use Illuminate\Auth\AuthenticationException;
use Illuminate\Http\JsonResponse;
use Illuminate\Validation\ValidationException;
use Symfony\Component\HttpKernel\Exception\HttpExceptionInterface;
use Throwable;

/** Renders any exception as application/problem+json (docs/02-architecture/api-contract.md). */
final class ProblemResponse
{
    private const CODES = [
        401 => 'unauthenticated',
        403 => 'forbidden',
        404 => 'not_found',
        405 => 'method_not_allowed',
        419 => 'session_expired',
        422 => 'validation_failed',
        429 => 'too_many_requests',
        503 => 'unavailable',
    ];

    public static function from(Throwable $e): JsonResponse
    {
        $status = match (true) {
            $e instanceof ValidationException => $e->status,
            $e instanceof AuthenticationException => 401,
            $e instanceof HttpExceptionInterface => $e->getStatusCode(),
            default => 500,
        };

        $code = self::CODES[$status] ?? ($status >= 500 ? 'server_error' : 'bad_request');

        $problem = [
            'type' => "https://huruf.app/problems/http.{$code}",
            'title' => __("problems.{$code}.title"),
            'status' => $status,
            'detail' => __("problems.{$code}.detail"),
            'code' => "http.{$code}",
        ];

        if ($e instanceof ValidationException) {
            $problem['errors'] = $e->errors();
        }

        $headers = $e instanceof HttpExceptionInterface ? $e->getHeaders() : [];

        return new JsonResponse($problem, $status, ['Content-Type' => 'application/problem+json'] + $headers, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    }
}
