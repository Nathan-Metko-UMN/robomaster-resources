# Code tour: HR_Go: recruiting and interview backend in Go, SCUT SouthChinaTiger, season 2024

<!-- source: https://github.com/scutrobotlab/HR_Go -->
<!-- section: team-admin/recruiting -->
<!-- about: Go backend from SCUT for team recruiting: sign-up, interview slots, scoring, admission, rooms and automatic SMS, with MySQL, etcd and Docker. -->

Web backend for a team's recruiting season: sign-up, interview slots, scoring, admission, rooms and SMS. Four Go services (go-zero, gRPC, etcd, MySQL) run in Docker on a server; no robot code. It was built for real use, but the README lists open gaps. The web pages are in the separate HR_Frontend repo.

[Repository](https://github.com/scutrobotlab/HR_Go) · SouthChinaTiger (South China University of Technology) · 2024 · license: GPL-3.0 · commit `d2c5be3` of 2023-11-26 · [README notes](../repos/scutrobotlab-hr-go.md)

## How it runs

1. Start-up: `hr-service/hr.go` (port 8090) and `hr-admin-service/admin.go` (port 8091) load YAML and start gRPC servers. Their configs register them in etcd as `hr.rpc` and `admin.rpc`.
2. Database: `NewServiceContext` in `hr-admin-service/internal/svc/servicecontext.go` opens MySQL, runs `common.AutoMigrate` over 19 models, then loads the shared config with `common.GetConfig`.
3. HTTP side: `hr-api/hr.go` (port 8888, applicants) and `hr-admin-api/hr-admin.go` (port 8889, interviewers) start REST servers. `RegisterHandlers` in each `internal/handler/routes.go` sets paths and JWT checks.
4. Request path: a handler in `internal/handler/` parses the request, a logic struct in `internal/logic/` calls the gRPC client, and the file named after that gRPC method in the service's `internal/logic/` queries MySQL.
5. Applicant steps, routed in `hr-api/internal/handler/routes.go`: login by token, `/apply`, `/time`, `/step`, `/result`. `getcanjoinlogic.go` in `hr-service` reports whether sign-up or slot choice is open, from dates in the time config table.
6. Interviewer list: `GetApplicants` in `hr-admin-service/internal/logic/getapplicantslogic.go` filters one group by state: unscored, scored, admitted, interview within 40 minutes, or checked in and needing a score. It returns 15 per page.
7. Admission: `admitsetlogic.go` and `admitresetlogic.go` in `hr-admin-api/internal/logic/applicant/` both call `SetApplicantAdmit`, with `Admit` true or false, for one applicant and one group.
8. SMS job: `InitCronJob` in `hr-admin-service/internal/cronjob/main.go` runs `SendSmsJob` every 1 minute. `sendsmsjob.go` stops if SMS is disabled (the default), takes a MySQL row lock, then sends messages with status `SendRightNow`.
9. SMS text: `GenerateSms` in `common/sms/generatesms.go` returns the saved message if one exists; else a handler in `smshandler.go` fills a `smsconfig.go` template. Invitations are due 1 hour before the slot; others are `Manual` or `DoNotSend`.
10. SMS output: `SendSms` in `common/sms/sendsms.go` calls the SMSBao HTTP API and turns its reply codes into errors. With `Debug` true it only prints the message.

## Read in this order

| File | What is there |
|---|---|
| [`hr-service/hr.proto`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/hr-service/hr.proto) | Applicant-side gRPC interface: login, form, exam questions, time choice, result. Best first read. |
| [`hr-admin-service/admin.proto`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/hr-admin-service/admin.proto) | Admin-side gRPC interface: applicants, scoring, remarks, times, SMS, rooms, schedule, config |
| [`docker-compose.yml`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/docker-compose.yml) | Four backend containers plus the frontend on port 8000, and the config files each one mounts |
| [`common/config.go`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/common/config.go) | Shared `Config`: URLs, groups, intent limits, OAuth. The path can be set with `COMMON_CONFIG_PATH`. |
| [`common/timeconfig.go`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/common/timeconfig.go) | Keys for season dates, such as `apply_form_start` and `publish_result_start` |
| [`common/sms/`](https://github.com/scutrobotlab/HR_Go/tree/d2c5be3056cdd1b58db81ba89a84c7416538f60b/common/sms) | SMS templates, rules for who gets which message, and the SMSBao sender |
| [`dal/model/`](https://github.com/scutrobotlab/HR_Go/tree/d2c5be3056cdd1b58db81ba89a84c7416538f60b/dal/model) | Generated table structs; the column comments (in Chinese) explain each field |
| [`dal/query/`](https://github.com/scutrobotlab/HR_Go/tree/d2c5be3056cdd1b58db81ba89a84c7416538f60b/dal/query) | Generated typed queries (gorm gen). Do not read or edit by hand. |
| [`dal/gen.go`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/dal/gen.go) | Generator that rebuilds `model` and `query` from a live MySQL database |
| [`hr-api/internal/handler/routes.go`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/hr-api/internal/handler/routes.go) | All applicant HTTP paths and which ones need a JWT |
| [`hr-admin-api/internal/handler/routes.go`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/hr-admin-api/internal/handler/routes.go) | All admin HTTP paths and which ones need a JWT |
| [`hr-service/internal/logic/`](https://github.com/scutrobotlab/HR_Go/tree/d2c5be3056cdd1b58db81ba89a84c7416538f60b/hr-service/internal/logic) | Applicant business logic, 27 files; only 3 were visible for this tour |
| [`hr-admin-service/internal/logic/`](https://github.com/scutrobotlab/HR_Go/tree/d2c5be3056cdd1b58db81ba89a84c7416538f60b/hr-admin-service/internal/logic) | Admin business logic, 60 files; `getapplicantslogic.go` is the largest one seen |
| [`hr-admin-service/internal/cronjob/`](https://github.com/scutrobotlab/HR_Go/tree/d2c5be3056cdd1b58db81ba89a84c7416538f60b/hr-admin-service/internal/cronjob) | The 1-minute automatic SMS job and its database lock |
| [`Makefile`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/Makefile) | Targets for code generation (`gen_dal`, `gen_api`, `gen_service`), builds and Dockerfiles |
| [`.github/workflows/go.yml`](https://github.com/scutrobotlab/HR_Go/blob/d2c5be3056cdd1b58db81ba89a84c7416538f60b/.github/workflows/go.yml) | Builds amd64 and arm64 images and pushes them to Docker Hub |

## To run it on your robot

- Shared settings: run `make init_config`, then edit `common/config.yaml` for your base, admin and WeChat URLs, group names, minimum and maximum number of group choices, and OAuth client.
- Login: applicants are keyed by a WeChat ID (`wechat_id` in `dal/model/applicants.gen.go`) and admins use SCUT's own OAuth account system. A US team must replace both; the login logic files were not visible.
- Servers: set the MySQL `DataSource` in `hr-service/etc/hr.yaml` and `hr-admin-service/etc/admin.yaml`, and the etcd hosts (default 127.0.0.1:2379) in all four `etc/` YAML files.
- SMS provider: `common/sms/sendsms.go` is written for the Chinese service SMSBao. Rewrite `SendSms` and `SmsBaoConfig` for a local SMS or email service.
- Message text: templates in `common/sms/smsconfig.go` are Chinese and signed with SCUT's lab name; the acceptance texts name the 2024 season and a September 20, 22:00 deadline. Rewrite them and keep the `${0}`, `${1}` placeholders.
- Fixed Chinese strings used in logic: `smshandler.go` compares group names, campus locations, online-meeting names and the freshman grade. Change these together with your form options and group names.
- List filters: the `state` values in `getapplicantslogic.go` and the check-in values stored in the `extend` JSON are Chinese strings. Change them in the frontend at the same time.

## Worth reusing

- `common/sms/`: message templates with numbered placeholders, a handler per message type and send states. Depends on the `dal` query code.
- `hr-admin-service/internal/cronjob/sendsmsjob.go`: scheduled job guarded by a MySQL `FOR UPDATE NOWAIT` row lock. Depends on gorm and `robfig/cron`.
- `dal/model/`: a ready database layout for applicants, intents, times, rooms, scores, remarks and admissions. Depends on gorm and MySQL.
- `admin.proto` and `hr.proto`: a full feature list and interface for a recruiting tool, usable as a specification in any language.
- `hr-service/internal/logic/getcanjoinlogic.go`: small open and close date check for sign-up and slot choice. Depends on the time config table.

## Watch out

- Unsafe defaults: the YAML files ship with JWT secret `12345678.debug`, the same in both APIs, and MySQL login `root:123456`. Change them, and use a different secret for each API.
- Permissions: admin routes check the JWT, but in the visible logic only `getoauthconfiglogic.go` checks for `SuperAdmin`. The visible delete and admit code has no role check. Review `common.GetUserInfo` before going live.
- `docker-compose.yml` pulls `scutrobotlab/...` images, but `go.yml` pushes to `scutrobot/...`. It also has no MySQL or etcd service and needs an existing external network named `hr`.
- `/api/admin/sms/receive` has no JWT check, and `sendsms.go` puts the SMS account name and password in the URL of a GET request.
- Deleting an applicant is a soft delete: the `applicants` row has `deleted_at`, so name, phone and form stay in MySQL. Plan a real purge for personal data.
- In `getapplicantslogic.go` the unscored filters ignore `deleted_at` on scores, so a soft-deleted score still hides an applicant. `From` and `To` are also one page too high, since pages start at 1.
- README gaps: no result export (manual SQL), no username and password login, no graphical room assignment, and some interview time changes need database edits. Create the `hr` database yourself.
- License is GPL-3.0. Only 101 of 254 text files were visible: `.api` files, the SQL file, `common/config.yaml.example`, and most login, room and scoring logic were not checked.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
