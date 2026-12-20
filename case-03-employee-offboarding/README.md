# 05 | IT Support — Employee Offboarding

[← Portfolio overview](../README.md)

**Jira:** ITSL-3 · Resolved / Fixed  
**Environment:** Simulated help desk, Jira Service Management, and Windows Server Active Directory  
**Lab date:** 9 December 2026

## Request

The simulated Accounts manager approved immediate offboarding for Jenny Saim. The request covered disabling the test account, removing its direct `Accounts-Staff` membership, and retaining the account record. [ITSL-2 documents the original onboarding](../case-02-new-starter-onboarding/README.md).

## Actions and verification

1. Logged the service request and its simulated approval in Jira. Checked that `jenny.saim` was enabled and directly belonged to `Accounts-Staff`.
2. Disabled the account in Active Directory and verified `Enabled = False`. Removed its direct `Accounts-Staff` membership and queried the account again. Both checks returned `False`, and the directory retained the account record.
3. Checked the domain controller’s Windows Security log. On the VM clock, event 4725 recorded the account disable at 02:40:08 and event 4729 recorded the group membership removal at 02:40:38.
4. Recorded the actions and verification in a Jira internal note. Set the resolution to **Fixed**, refreshed the ticket, and confirmed it still showed **Resolved**.

The checks covered the account state and direct membership in the named lab group. Workstation sign-in and existing sessions were outside the verification scope.

## Evidence

**Before** — The test account was enabled and belonged to the Accounts group.

![Active Directory shows the account enabled and a member of Accounts-Staff](01-directory-before.png)

**After** — The directory retained the account, with its enabled state and direct Accounts membership both set to false.

![Active Directory shows the account disabled and removed from Accounts-Staff](02-directory-after.png)

**Ticket closure** — Jira shows the offboarding request as Resolved with a Fixed resolution.

![ITSL-3 Jira ticket showing Resolved and Fixed](03-jira-resolution.png)
