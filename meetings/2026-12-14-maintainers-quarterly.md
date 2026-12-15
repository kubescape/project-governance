# Kubescape Maintainers' Quarterly Meeting, 2026-12-14

**Date:** 14 December 2026
**Type:** Quarterly maintainer meeting (per [GOVERNANCE.md](../GOVERNANCE.md#maintainer-meetings))

**Present:** Matthias Bertschy (@matthyx), Ben Hirschberg (@slashben), Rotem Refael (@rotemamsa), Amir Malka (@amirmalka), Bezalel Brandwine (@Bezbran, joined while travelling)

**Quorum:** 5 of 5 core maintainers present, so quorum was met for maintainer-level decisions.

---

## Summary

The meeting reviewed the status of the maintainers' work since the [2026-09-16 meeting](2026-09-16-maintainers-quarterly.md), the contribution process Matthias is putting in place, project usage, the roadmap items in progress, sandbox security testing and a runtime visibility gap in Docker-in-Docker environments. There were no changes to the maintainer team.

No decisions were taken.

---

## Discussion

### Maintainers and governance

No changes to the maintainer team. Amir's organization in [MAINTAINERS.md](../MAINTAINERS.md) will be listed as Independent for now, and other maintainers' organizations will be updated as they change (see A3).

**Contribution process.** Matthias presented the contribution process he is building, and the maintainers acknowledged it. Contributors open an issue first; a triager triages and assigns it, and only once the `triage-needed` label is removed may the contributor open a pull request for it. The goal is to keep contribution volume manageable and keep project work under control. The rules are in [#41](https://github.com/kubescape/project-governance/pull/41); the shared enforcement workflow ([kubescape/.project#4](https://github.com/kubescape/.project/pull/4)) is targeted to be in place by Christmas.

Khuswant contributed a document on the project's path to CNCF graduation ([#46](https://github.com/kubescape/project-governance/issues/46)). Its action items are to be reviewed and agreed offline (see A8).

### Project usage

The statistics server was repaired. Kubescape scans grew from about 15 million per month at the start of 2026 to about 20 million per month now, with a peak in July.

Scarf is no longer used by the project, and its configuration and references will be removed (see A6).

### Progress since the last meeting

* **API hardening:** all requests to Kubescape's in-cluster APIs are authenticated, released in November.
* **CRD-driven control plane:** done. The HTTP image-scan commands sent by cron jobs were replaced by images that create CRDs.
* **Runtime observability:** OpenTelemetry telemetry works across node-agent, synchronizer and operator. Matthias will write a design document for the target architecture so the work can be split and handed to contributors (see A7).
* **CEL controls:** Rotem completed the CEL controls project: Kubescape can run CEL rules, not only Rego.
* **Container profile signatures:** profiles are signed with Cosign for the KubeCon demo. Secure storage of the signing keys is still unresolved.
* **Multi-cluster data plane:** about 80% complete and on track for the end of the year.

### Attack paths in the CLI

A group of students is implementing attack paths in the Kubescape CLI as their end-of-studies project, following the design proposals in [designs-and-proposals](https://github.com/kubescape/designs-and-proposals) ([#49](https://github.com/kubescape/designs-and-proposals/pull/49), [#52](https://github.com/kubescape/designs-and-proposals/pull/52)). As part of the project they will interview a company that uses Kubescape, which may lead to a new entry in [ADOPTERS.md](../ADOPTERS.md).

### Agents and MCP

Kagent is moving from packages wired into the project towards a skill-based model, which changes how Kubescape integrates with it.

MCP support in the multi-cluster hub is open for external contributors once the hub is published (see A5). MCP endpoints must use TLS and API key authentication.

### Sandbox security

AI agents were used to attack the agent sandbox and try to escape it; the issues they found were fixed. Getting red-team access to models for this kind of testing is difficult because of the providers' requirements. Amir will follow up offline (see A1) and write a vision document for agent sandboxing (see A2).

### Runtime visibility in Docker-in-Docker

Docker-in-Docker environments are a blind spot for node-agent and Inspektor Gadget: system calls and network events inside nested containers could not be tracked or filtered correctly, because of the nested networking across containerd, CRI-O and bridge networks. Work on the eBPF event filtering is in progress in the Inspektor Gadget fork ([kubescape/inspektor-gadget#72](https://github.com/kubescape/inspektor-gadget/pull/72)).

---

## Action items

| # | Owner | Action | Due |
|---|-------|--------|-----|
| A1 | @amirmalka, @slashben, @matthyx | Sync offline on unrestricted model access for red-team testing of the sandbox | TBD |
| A2 | @amirmalka | Write a vision document for agent sandboxing: project and product direction, without implementation details | TBD |
| A3 | @slashben | Update organizations in MAINTAINERS.md | TBD |
| A4 | @slashben | Open a PR with these minutes | 2026-12 |
| A5 | @Bezbran | Open an issue for MCP support in the multi-cluster hub (TLS and API key authentication), for external contributors | After the hub is published |
| A6 | @matthyx | Remove Scarf configuration and references | TBD |
| A7 | @matthyx | Draft a design document for runtime observability, for review and for assigning tasks to contributors | Christmas break |
| A8 | Unassigned | Review the graduation-path document and agree on its action items | TBD |

---

## Next meeting

Next quarterly maintainer meeting: **TBD** (second Monday, three months out, per GOVERNANCE.md).
