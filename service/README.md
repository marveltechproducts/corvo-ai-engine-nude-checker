# Corvo detect service

Wraps NudeNet in `POST /detect` (raw image bytes, header `X-Nude-Checker-Key`).
Returns `{"detections":[{"class","score","box"}]}`. The key is `NUDE_CHECKER_KEY`;
without it every call is refused.

Build and run from the repo root:

    docker build -f Dockerfile.service -t corvo-nude-checker .
    docker run -p 8090:8090 -e NUDE_CHECKER_KEY=... corvo-nude-checker

Licence: AGPL-3.0. If you run a modified copy for others over a network, you must
offer them its source (AGPL section 13). Keep this repository public and keep
`NUDE_CHECKER_SOURCE_URL` pointing at it. Not legal advice.
