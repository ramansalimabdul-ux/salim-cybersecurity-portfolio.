# 04 | IT Support — New Starter Onboarding

[← Portfolio overview](../README.md)

**Lab case:** ITSL-2 · Resolved / Fixed  
**Tools:** Active Directory, Jira Service Management

**Request.** Set up a standard Active Directory account for a fictional new starter in Accounts and add it to the lab’s `Accounts-Staff` group.

**Action.** Took ownership of Jira service request `ITSL-2`, checked for existing directory objects, created Jenny Saim’s account and the lab role group, and added the account as a direct member.

**Result.** Verified the account was enabled, the password must change at first sign-in, and the requested membership was present. Saved the internal verification note and confirmed Jira still showed **Resolved** with **Fixed** after a refresh.

## Environment and scope

The exercise used Jira Service Management and one Windows Server virtual machine running Active Directory Domain Services in an Azure Cyber Range lab. Jenny Saim is the fictional employee in this exercise. `Accounts-Staff` is a Global Security group created for the exercise. Verification covered the directory account and group membership. Workstation sign-in and application access were outside the lab request.

## Evidence

### 1. Account details

![Active Directory output showing Jenny Saim’s lab account, Accounts department, enabled status and pwdLastSet at zero](active-directory-account.jpg)

The account is enabled. `pwdLastSet = 0` is the directory flag that requires a password change at the next sign-in.

### 2. Direct membership

![Accounts-Staff direct membership output showing Jenny Saim](accounts-staff-membership.jpg)

The `Accounts-Staff` membership query returned Jenny’s account directly. The account’s group check showed `Domain Users` and `Accounts-Staff`.

### 3. Jira closure

![ITSL-2 showing Resolved with resolution Fixed after a refresh](jira-closure.jpg)

The service request was resolved after the directory checks were recorded in an internal note. **Fixed** is the resolution configured in the lab’s Jira site.
