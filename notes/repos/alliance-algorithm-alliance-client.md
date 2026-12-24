# Alliance-Client: custom operator client, Alliance (NJUST), season 2026

<!-- source: https://github.com/Alliance-Algorithm/Alliance-Client -->
<!-- section: embedded/referee-ui -->
<!-- about: Avalonia and .NET 10 desktop client that shows RoboMaster 2026 match telemetry from MQTT and Protobuf; sending robot commands is still a stub. -->

Desktop heads-up display for RoboMaster 2026 operators, by team Alliance (Nanjing University of Science and Technology). It receives match telemetry over MQTT, decodes Protobuf messages and shows match and robot state. Per the library index it also rebuilds hero lob-shot images. Sending commands to robots is not implemented.

[Repository](https://github.com/Alliance-Algorithm/Alliance-Client) · C# · Alliance (Nanjing University of Science and Technology) · 2026 · license: not stated · last change 2026-08-07

## What you need

- Linux, Windows or macOS computer
- .NET SDK 10.0 or newer
- Avalonia (user interface framework)
- CommunityToolkit.Mvvm
- Microsoft.Extensions.DependencyInjection
- MQTT broker, default address 192.168.12.1 port 3333
- Optional editor: JetBrains Rider, VS Code with C# Dev Kit, or Visual Studio 2022

## Build and run

1. Run `dotnet --version` and check that it prints 10.0.x.
2. In the repository root, run `dotnet restore`, then `dotnet build`. The build also generates the C# classes from the Protobuf file.
3. Set `Mqtt.Host`, `Mqtt.Port` and `Mqtt.ClientId` in `src/Alliance.Client/appsettings.json`. The client ID is digits only and matches the robot number (default `101`).
4. For local testing, create `appsettings.Local.json` with only the values to override, for example `Mqtt.Host` set to `localhost`. Git ignores this file.
5. Start the client with `dotnet run --project src/Alliance.Client`.
6. Run the tests with `dotnet test`.

## Where things are

| Path | What is there |
|---|---|
| `proto/rm_client.proto` | Protobuf message definitions for match state, robot state and more |
| `src/Alliance.Client/Features/Telemetry/` | MQTT reception, Protobuf decoding, and the thread-safe state store |
| `src/Alliance.Client/Features/Hud/` | Overlay views: match timer, team panels, robot status bar, current robot panel |
| `src/Alliance.Client/Features/Control/` | Command service interface and its empty placeholder implementation |
| `src/Alliance.Client/Features/Settings/` | Settings classes and settings dialog |
| `src/Alliance.Client/Infrastructure/Bootstrap/AppBootstrapper.cs` | Registers all services for dependency injection |
| `src/Alliance.Client/Shell/` | Main window and a message viewer window |
| `src/Alliance.Client/Styles/` | Avalonia style files for the overlay and theme |
| `tests/Alliance.Client.Tests/` | Smoke tests and telemetry mapping tests |
| [`docs/`](https://github.com/Alliance-Algorithm/Alliance-Client/tree/main/docs) | Documentation folder; its contents were not reviewed for this note |
| [`packaging/`](https://github.com/Alliance-Algorithm/Alliance-Client/tree/main/packaging) | Packaging folder; the README does not describe it |
| [`radar-message.md`](https://github.com/Alliance-Algorithm/Alliance-Client/blob/main/radar-message.md) | By its name, notes on radar station messages; not reviewed for this note |

## Good to know

- Commands are a stub: `NoOpCommandService` implements `ICommandService` but sends nothing. A team that wants to control robots from this client must write that service.
- Data flow: `MqttTelemetryService` subscribes to topics and decodes messages, `TelemetryStore` holds the combined state, and property-change events update the overlay.
- To add a telemetry field: edit `proto/rm_client.proto`, rebuild, add an `Apply` method in `TelemetryStore`, add the field to `TelemetrySnapshot`, then bind it in the view model and AXAML view.
- The library index says the client rebuilds hero lob-shot images sent with forward error correction (FEC). The README does not mention this or explain how to set it up.
- The README does not list the MQTT topics or explain how to simulate match data without a broker. It does list a `DesignTimeTelemetryService.cs` file but does not describe its use.
- The Protobuf build generates message types only, because `GrpcServices` is `None`. Change that property in `Alliance.Client.csproj` if gRPC services are needed.
- The README gives no latency measurements, match results or steps for building an installer.
- No license is stated, so reuse terms are unknown. Ask the authors before reusing the code.
- Created 2026-06-11 and last changed 2026-08-07. It targets the 2026 season, so compare the message definitions with the current RoboMaster protocol before using it in a later season.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
