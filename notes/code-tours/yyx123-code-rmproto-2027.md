# Code tour: rmproto-2027: RoboMaster 2027 protocol in Go and Protobuf, season 2027, team unknown

<!-- source: https://github.com/yyx123-code/rmproto-2027 -->
<!-- section: embedded/referee-ui -->
<!-- about: Go module with Protobuf messages for the RoboMaster 2027 custom operator client and a serial port package, based on protocol V1.0.0 (2026-10-29). -->

A Go library, not a runnable program. It defines the messages between a custom operator client, the referee server and the robot, plus a `serialport` package. It targets protocol V1.0.0 (2026-10-29). 33 client messages are registered and three smoke tests exist. No network or serial port code is visible in the shown files.

[Repository](https://github.com/yyx123-code/rmproto-2027) · 2027 · license: not stated · commit `e0badb4` of 2026-11-30

## How it runs

1. Generate client code: `make proto-client` in `Makefile` runs `protoc` with `--go_out=paths=source_relative:.` on the `.proto` files. `client/client.pb.go` is the generated Go file, already in the repository.
2. Generate serial code: `make proto-serialport` in `Makefile` runs the Docker image `ghcr.io/wintbiit/tsf4g:latest` on `serialport/serialport.xml`, then `go mod tidy`, `goimports` and `gofmt`. `serialport/serialport.tdr.go` is the Go file in that package.
3. Package load: `init()` in `client/protomap.go` calls `registerProtoMessage` for 33 messages. Each gets a factory in `ProtoMessageFactories` under its full name, its short name and the lowercase form of both.
4. Receive: your code gets a message name and bytes from its own transport, then calls `NewMessageByName(name)` in `client/protomap.go`. It tries the exact name, then lowercase, and returns an empty message or `false`.
5. Decode: call `proto.Unmarshal` on that message, then read fields with getters such as `GetGameResult()`. `client/smoke_test.go` shows the full round trip with `GameStatus`.
6. Server to client data in `client/client.proto`: `RobotDynamicStatus` at 10 Hz, `GameStatus` at 5 Hz, and `GlobalUnitStatus`, `RobotStaticStatus`, `RobotModuleStatus` and `RobotPosition` at 1 Hz. `Event` and `PenaltyInfo` are sent when triggered.
7. Client to robot over the video link, in `client/client.proto`: `KeyboardMouseControl` and `CustomControl` (60 bytes at most), both at 75 Hz.
8. Client to server commands in `client/client.proto`: `CommonCommand`, `RobotPerformanceSelectionCommand`, `RuneActivateCommand`, `DartCommand` and `SentryCtrlCommand`. They are sent on trigger, at 10 Hz at most.
9. Server feedback in `client/client.proto`: `RobotPerformanceSelectionSync`, `RuneStatusSync`, `DartSelectTargetStatusSync` and `SentryStatusSync` at 1 Hz. `SentryCtrlResult` returns `result_code`, where 0 is success.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/README.md) | Protocol version V1.0.0 (20261029) and a link to the official protocol page on the RoboMaster forum. No usage guide in the part shown. |
| [`client/client.proto`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/client/client.proto) | Main file. `RobotId` and `ClientId` tables, then every client message with Chinese comments giving direction, send rate and field meaning. |
| [`client/protomap.go`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/client/protomap.go) | `ProtoMessageFactories`, `registerProtoMessage` and `NewMessageByName`: create a message from its name. |
| [`client/smoke_test.go`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/client/smoke_test.go) | Three tests, for `GameStatus`, `MapClickInfo` with `MapClickCmd`, and `SentryStatusSync`. Comments mark what is new in 2027. Also the best usage example. |
| [`client/client.pb.go`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/client/client.pb.go) | Go code generated from `client/client.proto`. Do not edit by hand. Contents not shown to this review. |
| [`serialport/serialport.xml`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/serialport/serialport.xml) | Input definition for the serial port package, read by the tsf4g tool. Contents not shown to this review. |
| [`serialport/serialport.tdr.go`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/serialport/serialport.tdr.go) | Go code of the serial port package. Contents not shown to this review. |
| [`Makefile`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/Makefile) | Targets `lint` (`buf format`), `proto-client` (`protoc`) and `proto-serialport` (Docker, `goimports`, `gofmt`). |
| [`go.mod`](https://github.com/yyx123-code/rmproto-2027/blob/e0badb499608e3a285e1e468a339c4606c6a94c1/go.mod) | Go module file. Contents not shown. `client` needs `google.golang.org/protobuf`. |

## To run it on your robot

- Transport: nothing shown opens a network connection or serial port. Write that part yourself and pass message names and bytes to `client/protomap.go`.
- Robot identity: choose your robot from `RobotId` and your operator client from `ClientId` in `client/client.proto`. Red robots use 1 to 11 and blue robots 101 to 111. Example: red hero is robot 1 and client 0x0101.
- Go import path: `go_package` in `client/client.proto` is `github.com/yyx123-code/rmproto-2027/v2027/client`, but the folder is `client/`. If you fork, set this option and the module path in `go.mod`, then regenerate.
- C#: `csharp_namespace` in `client/client.proto` is `RoboSouls.JudgeSystem.RoboMaster2027UC.Proto`. Change it for your project and run `protoc` yourself, because `Makefile` has no C# target.
- Other languages: run `protoc` on `client/client.proto` for C++ or Python. The name lookup in `client/protomap.go` is Go only and must be rewritten.
- New protocol version: edit `client/client.proto`, run `make proto-client` (needs `protoc` and its Go plugin `protoc-gen-go`), then add each new message by hand to `init()` in `client/protomap.go`. That list is not generated.
- Serial protocol change: edit `serialport/serialport.xml` and run `make proto-serialport`. This needs Docker, access to `ghcr.io`, Go, `goimports` and `gofmt`.

## Worth reusing

- `client/client.proto`: message definitions usable from any language with a Protobuf compiler. Depends only on proto3.
- `client/protomap.go`: message lookup by name, ignoring case. Depends on `google.golang.org/protobuf` and the generated types.
- `RobotId` and `ClientId` in `client/client.proto`: ID tables for robots, bases, outposts and operator clients, and 0x8080 for the referee server.
- `Event.EventID` in `client/client.proto`: 16 event types, with the format of the `param` string in the comments. Useful for an operator display.
- `client/smoke_test.go`: short encode and decode examples to copy for tests of other messages. Depends on the `client` package.

## Watch out

- Outpost control codes differ. `outpost_R_status` in `GlobalUnitStatus`: 1 own full, 2 own temporary, 3 enemy temporary, 4 enemy full. Events 5 and 6: 1 red temporary, 2 red full, 3 blue temporary, 4 blue full.
- `game_result` and `end_reason` in `GameStatus` are valid only in the settlement stage (5) and are 255 otherwise. A `game_result` of 0 means a draw, but the Go getter also returns 0 for a missing field, so check `current_stage` first.
- Enum fields are declared as plain `uint32` or `int32`, for example `current_stage` and `event_id`. The compiler does not check their values, so convert and check them yourself.
- `field_state` in `RobotStaticStatus` is reversed from what you may expect: 0 is on the field, 1 is not. `connection_state` uses 1 for connected.
- `last_projectile_fire_rate` in `RobotDynamicStatus` is the muzzle speed of the last projectile, not shots per second. The comments give no unit for it, nor for heat or power.
- Array order matters: `robot_health` lists own robots 1, 3, 4, 7, then enemy 1, 3, 4, 7. IDs 2 and 102 are reserved, and comments call robot 1 the heavy robot while the enum says `HERO`.
- The 60-byte limit of `CustomControl` and the send rates exist only as comments. `client/protomap.go` does not check them. `SentryCtrlCommand` also has no command 2.
- No license is stated and only V1.0.0 is covered. This review did not see the `serialport` files or part of `client/client.proto` (map click, radar and assembly messages). Compare with the official document before use.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
