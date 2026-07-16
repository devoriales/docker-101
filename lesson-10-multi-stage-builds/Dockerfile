# --- Stage 1: build ---------------------------------------------------------
FROM golang:1.26 AS builder

WORKDIR /app
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -o server .

# --- Stage 2: runtime -------------------------------------------------------
FROM alpine:3.24

WORKDIR /app
COPY --from=builder /app/server .

CMD ["./server"]
