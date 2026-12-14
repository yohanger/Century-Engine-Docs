---
title: "Version compatibility"
sidebar_position: 3
---

This documentation describes Century Engine 1.0.0 at the selected source revision. A project's game version, documentation version, package version and serialized resource format version are independent values. Do not use one as a substitute for another when diagnosing compatibility.

The inspected Widget, Blueprint and save models declare their own format versions. A linked scene or prefab also has identity and reference constraints; upgrading a game is not achieved by manually replacing its version string. Retain an independent project backup before opening it in a different engine revision. Check the current engine's release notes when they are available; this edition does not invent historical change notes.

When reporting a documentation discrepancy, include the engine revision, resource type, exact visible behavior and the corresponding documentation page.
