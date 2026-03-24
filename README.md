# docker-hello

A minimal Python web service in Docker that responds with "Hello, World!".

## Build

This reads the Dockerfile and makes the actual container by following the recipe steps in the Dockerfile.

```bash
docker build -t docker-hello .
```

## Run

This runs the container, and maps port 8080 on our computer to port 8080 within the container. These could be two different ports if you want.

```bash
docker run -p 8080:8080 docker-hello
```

## Test

Once the container is running, you can connect to it via your web browser, or the `curl` command line tool.

```bash
curl http://localhost:8080
```
