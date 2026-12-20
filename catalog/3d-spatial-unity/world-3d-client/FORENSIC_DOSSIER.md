# WORLD-OF-METARANG / `world-3d-client` (`REPO-028`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage7a-spatial` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `0880bc19065ebca306704de673cd259ff618f58e` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/world-3d-client` (`REPO-028`, `Meta_Linked_World (com.metargb.linkedworld)`, `AGPL-3.0-only`) — Multi-platform Unity 6 (`6000.2.6f2`, URP `17.2.0`) 3D Metaverse client supporting Windows Standalone, Android/Quest 3 OpenXR (`1.15.1` + `androidxr-openxr 1.0.1` + `XR Hands 1.6.1`), and Browser WebGL via dual transport stacks (Native gRPC + Bidirectional gRPC Streaming `RealtimeStreamService.Open`, WebGL `.jslib` WebSocket bridges, and Mirror Networking), Addressables `2.7.6` dynamic scene streaming, Ready Player Me avatars, vehicle/minimap/day-night extensions, and dedicated game server ticket handshakes.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-028` · `WORLD-OF-METARANG/world-3d-client` |
| **Science Branch** | `3d-spatial-unity` |
| **Execution Plane** | `Spatial-Unity-GIS` (`unity6-urp-openxr-webgl-client`) |
| **Criticality Tier** | `Tier-1-Mission-Critical` |
| **Audit Readiness** | **`83%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `0880bc19065ebca306704de673cd259ff618f58e` |
| **Footprint** | `5881` tracked files · `254` non-test modules · `50,709` non-test LOC · `35` test files (`0` executable suites) · `414` indexed exported symbols |
| **Atomic-Lock Peers** | `world-3d-server, assets-3d-models, shared-contracts, sso-core, ci-actions` |
| **Bale Working Group** | `repo:world-3d-client` (`team_chat_id: 4662887635`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `ProjectSettings/ProjectVersion.txt`
- `Packages/manifest.json`
- `Assets/Script/Addressable/Meta_NetworkBootManager.cs`
- `Assets/Script/Addressable/Meta_SceneFlowManager.cs`
- `Assets/Script/Login/Runtime/Meta_LoginManager.cs`
- `Assets/Scripts/Network_A/Auth/AuthManager.cs`
- `Assets/Scripts/Network_A/Core/GrpcNativeUnaryClient.cs`
- `Assets/Scripts/Network_A/Realtime/Transport/GrpcStreaming/GrpcStreamingRealtimeTransport.cs`
- `Assets/Scripts/Network_A/GameServerControl/GameServerTicketClient.cs`
- `Assets/Plugins/WebGL/RealtimeWebGLWebSocket.jslib`
- `Assets/Plugins/WebGL/WebSocketWebGL.jslib`
- `Assets/Scenes/Grpc/DedicatedGameServerScene.unity`
- `Assets/Scenes/Grpc/Grpc_Webgl.unity`

Representative indexed symbols (full `414`-symbol snapshot archived in `code-graph/snapshots/repos/world-3d-client.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |
| `Meta_LoadScene` | `class` | `Assets/Script/Addressable/Meta_LoadScene.cs:7` |
| `Meta_NetworkBootManager` | `class` | `Assets/Script/Addressable/Meta_NetworkBootManager.cs:15` |
| `Meta_SceneFlowManager` | `class` | `Assets/Script/Addressable/Meta_SceneFlowManager.cs:14` |
| `Meta_Authenticator` | `class` | `Assets/Script/Authentication/Meta_Authenticator.cs:11` |
| `AuthRequestMessage` | `struct` | `Assets/Script/Authentication/Meta_Authenticator.cs:15` |
| `AuthResponseMessage` | `struct` | `Assets/Script/Authentication/Meta_Authenticator.cs:17` |
| `Meta_CinemachineInput` | `class` | `Assets/Script/Cinemachine/Meta_CinemachineInput.cs:17` |
| `Meta_CursorAction` | `class` | `Assets/Script/Core/Runtime/Meta_CursorAction.cs:13` |
| `Meta_OnPlatformEnable` | `class` | `Assets/Script/Core/Runtime/Meta_OnPlatformEnable.cs:7` |
| `Meta_SceneManager` | `class` | `Assets/Script/Core/Runtime/Meta_SceneManager.cs:9` |
| `AutoSceneChange` | `class` | `Assets/Script/Core/Runtime/Meta_SceneManager.cs:38` |
| `Meta_SpawnManager` | `class` | `Assets/Script/Extentions/Avatar Spawn/Meta_SpawnManager.cs:5` |
| `CommandResultType` | `enum` | `Assets/Script/Extentions/Command/CommandContext.cs:3` |
| `CommandContext` | `class` | `Assets/Script/Extentions/Command/CommandContext.cs:10` |
| `CommandProcessor` | `class` | `Assets/Script/Extentions/Command/CommandProcessor.cs:3` |
| `DestroyCommand` | `class` | `Assets/Script/Extentions/Command/Commands/DestroyCommand.cs:6` |
| `FPSCommand` | `class` | `Assets/Script/Extentions/Command/Commands/FPSCommand.cs:4` |
| `MuteCommand` | `class` | `Assets/Script/Extentions/Command/Commands/MuteCommand.cs:5` |
| `TeleportCommand` | `class` | `Assets/Script/Extentions/Command/Commands/TeleportCommand.cs:5` |
| `UnstuckCommand` | `class` | `Assets/Script/Extentions/Command/Commands/UnstuckCommand.cs:6` |
| `ConsoleCommandSO` | `class` | `Assets/Script/Extentions/Command/ConsoleCommandSO.cs:2` |
| `ConsoleDatabase` | `class` | `Assets/Script/Extentions/Command/ConsoleDatabase.cs:3` |
| `ConsoleManager` | `class` | `Assets/Script/Extentions/Command/ConsoleManager.cs:8` |
| `NetworkCommandExecutor` | `class` | `Assets/Script/Extentions/Command/NetworkCommandExecutor.cs:5` |
| `Meta_DayNightCycle` | `class` | `Assets/Script/Extentions/Day Night Cycle/Meta_DayNightCycle.cs:8` |
| `CameraForceRenderByIndex` | `class` | `Assets/Script/Extentions/Mini Map/CameraForceRenderByIndex.cs:10` |
| `Meta_MiniMap` | `class` | `Assets/Script/Extentions/Mini Map/Meta_MiniMap.cs:8` |
| `Meta_VehicleButtonData` | `class` | `Assets/Script/Extentions/Object Spawn/Meta_VehicleButtonData.cs:5` |
| `SpawnKeys` | `struct` | `Assets/Script/Extentions/Object Spawn/Meta_VehicleSpawnController.cs:275` |

### 3. Layer-3 Cross-Repository Protocol & Contract Verification

- **`world_3d_server_grpc_parity`:** Client Network_A (`GrpcNativeUnaryClient.cs`, `GrpcStreamingRealtimeTransport.cs`, `ServerConfig.cs`) targets `metaverse.v1.AuthService`, `metaverse.v1.HealthService`, and `metaverse.v1.realtime.RealtimeStreamService.Open` on `dev-world-3d.metarang.com:443` (gRPC-Web) and `:50052` (native gRPC TLS), matching `world-3d-server/server/protos/**` and `shared-contracts/proto/world3d/**`.
- **`dedicated_ticket_handshake`:** `GameServerTicketClient.cs` and `DedicatedGameTicketClient.cs` request single-use join tickets from `world-3d-server` control plane (`https://dev-world-3d.metarang.com`) before opening WebSocket/Mirror gameplay sessions.
- **`assets_3d_ktx2_drift`:** `Packages/manifest.json` lacks `com.unity.cloud.ktx` (KTX2/Basis Universal transcoder) and pins `org.khronos.unitygltf` to a local Windows drive path (`file:E:/Meta RGB/...`), creating an ingestion mismatch with `assets-3d-models` `.glb`/`.ktx2` pipelines.
- **`spatial_audio_drift`:** Audio currently relies on stock `AudioMixer` (`MuteCommand.cs`) and WebRTC voice signaling constants (`RealtimeMessageTypes.cs:45-47`); neither Meta XR Audio SDK nor VME2 HRTF spatializer is installed in `Packages/manifest.json`.

### 4. Layer-4 Security, Privacy, Transport & Zero-Override CI Forensics

| Finding ID | Severity | File / Line Anchor | Forensic Evidence & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-W3C-01` | **CRITICAL** | `Packages/manifest.json:26` | **Hardcoded Windows absolute developer path for UnityGLTF breaks reproducible builds & CI** — `org.khronos.unitygltf` resolves to `file:E:/Meta RGB/Packages/UnityGLTF-release-2.15.0/UnityGLTF-release-2.15.0`, guaranteeing Unity Package Manager resolution failure on every Linux CI runner, macOS workstation, or external open-source contributor machine. |
| `SEC-W3C-02` | **CRITICAL** | `Assets/Script/Login/Runtime/Meta_LoginManager.cs:87-107` | **Plaintext password persistence in Unity PlayerPrefs** — `Meta_LoginManager.cs` reads and writes raw citizen passwords in plaintext via `PlayerPrefs.SetString("SavedPassword", PasswordInput.text)` (stored unencrypted in Windows Registry / macOS plist / Android XML / browser IndexedDB). |
| `SEC-W3C-03` | **HIGH** | `Assets/Scripts/Network_A/Core/GrpcNativeUnaryClient.cs:127; Assets/Scripts/Network_A/Realtime/Transport/GrpcStreaming/GrpcStreamingRealtimeTransport.cs:284-287; Assets/Scripts/Network_A/Auth/ServerConfig.cs:24,71,183; Assets/Scripts/Network_A/Realtime/Core/RealtimeConfig.cs:9,38,132` | **Insecure plaintext gRPC (`ChannelCredentials.Insecure`) & `ws://` downgrade defaults plus legacy `irpsc.com` endpoints** — Native unary and streaming gRPC clients silently fall back to `ChannelCredentials.Insecure` whenever `UseTls` is false or URI begins with `http://`/`grpc://`; `RealtimeConfig` defaults to `ws://127.0.0.1:8080`, and `Meta_AutoStart.cs:35,44` / `Meta_LoginManager.cs:163,168` hardcode legacy `3ddevelop.irpsc.com` and `accounts.irpsc.com`. |
| `SEC-W3C-04` | **HIGH** | `Packages/manifest.json:1-70; ProjectSettings/ProjectSettings.asset` | **Missing KTX2/Basis Universal transcoder, missing Meta XR Audio / VME2 spatializer, and template bundle IDs** — Zero `com.unity.cloud.ktx` (KTX2/Basis Universal) or Meta XR Audio SDK / VME2 spatializer dependencies exist in `Packages/manifest.json`; Standalone, VisionOS, and iOS `applicationIdentifier` entries still retain `com.Default-Company.VR-Template`. |
| `SEC-W3C-05` | **HIGH** | `.github/workflows/metarang-core.yml:16-36; Assets/Scripts/Network_A/Tests/` | **Zero automated NUnit EditMode/PlayMode tests & CI sequential AI queue violation** — All 35 test scripts under `Assets/Scripts/Network_A/Tests/` are manual MonoBehaviour smoke controllers (`0` `[Test]`/`[UnityTest]` methods); `.github/workflows/metarang-core.yml` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]` and uses broad top-level `write` permissions. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 0 NUnit [Test]/[UnityTest] automated EditMode/PlayMode tests (35 C# files / 13,200+ LOC under Assets/Scripts/Network_A/Tests/ are manual MonoBehaviour smoke-test controllers); Unity 6000.2.6f2 headless editor is required for compilation and PlayMode execution.
- **Primary Stack:** Unity 6 (6000.2.6f2), C# (URP 17.2.0), OpenXR 1.15.1, AndroidXR 1.0.1, AR Foundation 6.2.0, XR Interaction Toolkit 3.2.1, XR Hands 1.6.1, Addressables 2.7.6, Mirror Networking, Native gRPC (Grpc.Core), WebGL .jslib WebSocket Bridges, RTL TextMeshPro 3.4.5

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-W3C-01-UPM-KTX2` | **P0** | `WORLD-OF-METARANG/world-3d-client (atomic peer: assets-3d-models)` | Replace `file:E:/Meta RGB/...` in `Packages/manifest.json:26` with OpenUPM/git-tagged `org.khronos.unitygltf` and install `com.unity.cloud.ktx` (KTX2/Basis Universal) + update Standalone/iOS/VisionOS bundle IDs to `com.metargb.linkedworld`. | `! grep -q 'file:E:/' Packages/manifest.json && grep -q 'com.unity.cloud.ktx' Packages/manifest.json` |
| `MR-W3C-02-AUTH-TLS` | **P0** | `WORLD-OF-METARANG/world-3d-client (atomic peer: world-3d-server, sso-core)` | Remove plaintext `SavedPassword` from `PlayerPrefs` (`Meta_LoginManager.cs:87-107`) in favor of OS-backed refresh-token storage, enforce TLS-only (`SslCredentials` / `wss://`) in non-`UNITY_EDITOR` builds (`GrpcNativeUnaryClient.cs`, `GrpcStreamingRealtimeTransport.cs`), and externalize all `dev-world-3d.metarang.com` / `irpsc.com` URLs into ScriptableObject environment profiles. | `! rg -n 'SavedPassword|ChannelCredentials\.Insecure' Assets/Script Assets/Scripts/Network_A/Core Assets/Scripts/Network_A/Realtime/Transport` |
| `MR-W3C-03-AUDIO-TESTS-CI` | **P1** | `WORLD-OF-METARANG/world-3d-client (atomic peer: ci-actions, world-3d-server)` | Integrate Meta XR Audio SDK / VME2 spatial audio bindings aligned with `world-3d-server` V8 directional voice, add NUnit EditMode tests (`[Test]`) for `ServerConfig`, `AuthDtos`, `RealtimeEnvelope`, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `grep -q 'needs: \[governance, security-gate\]' .github/workflows/metarang-core.yml && rg -q '\[Test\]' Assets/` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی معماری (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/world-3d-client`** (`REPO-028`) در شاخه علمی **`3d-spatial-unity`**، لایه اجرایی **`Spatial-Unity-GIS`** و سطح حیاتی **`Tier-1-Mission-Critical`** با امتیاز آمادگی **`83%`** روی کامیت پایه `0880bc19065ebca306704de673cd259ff618f58e` ممیزی شد. کلاینت سه‌بعدی چندسکویی متاورس رنگ مبتنی بر Unity 6 (`6000.2.6f2` و URP `17.2.0`) با پشتیبانی از Windows Standalone، هدست‌های Android/Quest 3 OpenXR (`1.15.1`، `androidxr-openxr 1.0.1` و `XR Hands 1.6.1`) و مرورگر WebGL از طریق دو لایه ارتباطی (gRPC نیتیو و استریم دوطرفه `RealtimeStreamService.Open`، پل‌های WebSocket تحت `.jslib` و شبکه Mirror)، بارگذاری پویا با Addressables `2.7.6`، آواتارهای Ready Player Me، ماژول‌های خودرو/مینی‌مپ/چرخه شب‌وروز و دست‌دادن تیکت سرور اختصاصی.

- **ابعاد کد منبع:** `5881` فایل ردیابی‌شده، `254` ماژول غیرتست (`50,709` خط کد)، `35` فایل تست/خودآزمون و `414` نماد استخراج‌شده در `code-graph`.
- **همسایگان قفل اتمی:** `world-3d-server, assets-3d-models, shared-contracts, sso-core, ci-actions` · **گروه بله:** `4662887635`.

### ۲. یافته‌های کلیدی امنیتی، پروتکلی و بدهی فنی
- **`SEC-W3C-01` (CRITICAL) — `Packages/manifest.json:26`:** Hardcoded Windows absolute developer path for UnityGLTF breaks reproducible builds & CI.
- **`SEC-W3C-02` (CRITICAL) — `Assets/Script/Login/Runtime/Meta_LoginManager.cs:87-107`:** Plaintext password persistence in Unity PlayerPrefs.
- **`SEC-W3C-03` (HIGH) — `Assets/Scripts/Network_A/Core/GrpcNativeUnaryClient.cs:127; Assets/Scripts/Network_A/Realtime/Transport/GrpcStreaming/GrpcStreamingRealtimeTransport.cs:284-287; Assets/Scripts/Network_A/Auth/ServerConfig.cs:24,71,183; Assets/Scripts/Network_A/Realtime/Core/RealtimeConfig.cs:9,38,132`:** Insecure plaintext gRPC (`ChannelCredentials.Insecure`) & `ws://` downgrade defaults plus legacy `irpsc.com` endpoints.
- **`SEC-W3C-04` (HIGH) — `Packages/manifest.json:1-70; ProjectSettings/ProjectSettings.asset`:** Missing KTX2/Basis Universal transcoder, missing Meta XR Audio / VME2 spatializer, and template bundle IDs.
- **`SEC-W3C-05` (HIGH) — `.github/workflows/metarang-core.yml:16-36; Assets/Scripts/Network_A/Tests/`:** Zero automated NUnit EditMode/PlayMode tests & CI sequential AI queue violation.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-W3C-01-UPM-KTX2` (P0):** Replace `file:E:/Meta RGB/...` in `Packages/manifest.json:26` with OpenUPM/git-tagged `org.khronos.unitygltf` and install `com.unity.cloud.ktx` (KTX2/Basis Universal) + update Standalone/iOS/VisionOS bundle IDs to `com.metargb.linkedworld`. — دستور راستی‌آزمایی: `! grep -q 'file:E:/' Packages/manifest.json && grep -q 'com.unity.cloud.ktx' Packages/manifest.json`
- **`MR-W3C-02-AUTH-TLS` (P0):** Remove plaintext `SavedPassword` from `PlayerPrefs` (`Meta_LoginManager.cs:87-107`) in favor of OS-backed refresh-token storage, enforce TLS-only (`SslCredentials` / `wss://`) in non-`UNITY_EDITOR` builds (`GrpcNativeUnaryClient.cs`, `GrpcStreamingRealtimeTransport.cs`), and externalize all `dev-world-3d.metarang.com` / `irpsc.com` URLs into ScriptableObject environment profiles. — دستور راستی‌آزمایی: `! rg -n 'SavedPassword|ChannelCredentials\.Insecure' Assets/Script Assets/Scripts/Network_A/Core Assets/Scripts/Network_A/Realtime/Transport`
- **`MR-W3C-03-AUDIO-TESTS-CI` (P1):** Integrate Meta XR Audio SDK / VME2 spatial audio bindings aligned with `world-3d-server` V8 directional voice, add NUnit EditMode tests (`[Test]`) for `ServerConfig`, `AuthDtos`, `RealtimeEnvelope`, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `grep -q 'needs: \[governance, security-gate\]' .github/workflows/metarang-core.yml && rg -q '\[Test\]' Assets/`

</div>
