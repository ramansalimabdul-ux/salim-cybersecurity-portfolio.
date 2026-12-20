# 03 | IT Support — Windows Account Lockout

[← Portfolio overview](../README.md)

**Lab case:** ITSL-1 · Completed / Fixed  
**Tools:** Active Directory, Windows Security logs, Jira Service Management

A simulated employee reported being unable to sign in after several password attempts. I triaged the request in Jira Service Management, reproduced and diagnosed the lockout in Active Directory, recovered the test account, and verified that the domain controller accepted the new credentials.

**Lab environment:** One Windows Server virtual machine in an Azure Cyber Range, Active Directory Domain Services, Windows Security logs, and Jira Service Management. Alex Morgan is a fictional employee.

## Investigation and recovery

| Step | What I did and verified |
| --- | --- |
| Triage | Logged the request as an incident in Jira. Assigned Medium priority for a single user whose work was blocked. |
| Reproduce | Applied a test-account policy with a three-attempt threshold. After three controlled failures, Active Directory showed the account as enabled and locked. Security Event `4740` recorded the lockout. |
| Unlock | Used **Unlock account** in Active Directory Users and Computers. The account stayed enabled, and Security Event `4767` confirmed the unlock. |
| Troubleshoot | The next sign-in failed. Set a temporary password and verified the administrative reset in Event `4724`. Changed the temporary password and checked the updated password timestamp. When a retry failed, Event `4625` substatus `0xC000006A` indicated an incorrect password. I paused further attempts to avoid another lockout. |
| Verify | After the 30-minute counter window, a directory query authenticated with the test user’s new credentials. Event `4624` recorded the successful logon. The account was enabled and unlocked with zero failed attempts. |
| Close | Saved the verification note in Jira. The Resolve form initially offered no choices because the site had no resolution values. Once **Fixed** was available, I resolved the ticket and refreshed it to verify the saved status. |

## Evidence

### 1. Lockout rule applied to the test account

![Effective Active Directory policy showing a threshold of three failed attempts and a 30-minute reset window and lockout duration](active-directory-lockout-policy.jpg)

The policy `itsl-1-alex-lockout` applied to the test user. It set the threshold to three failed attempts, with a 30-minute counter reset window and a 30-minute lockout duration.

### 2. Windows audit trail for the recovery

![Chronological Windows Security records for the lockout, unlock, password resets, password change and successful authentication](windows-security-timeline.jpg)

The Security log records the lockout (`4740`), manual unlock (`4767`), administrative password resets (`4724`), password change (`4723`), and successful logon (`4624`). The screenshot shows Audit Success records associated with the test account. Times are from the lab server clock.

### 3. Account state after successful authentication

![Terminal output showing the test account, successful logon event 4624, unlocked status and zero failed attempts](active-directory-verification.jpg)

The new credentials authenticated against the domain controller. Active Directory showed the test account enabled and unlocked with zero failed attempts.

### 4. Recovery recorded in Jira

![Cropped Jira internal note describing the reset, successful authentication and test scope](jira-verification-note.jpg)

The internal note records the recovery steps, verification result, and scope on `ITSL-1`.

### 5. Ticket closure verified after refresh

![Jira issue ITSL-1 showing Completed status and Fixed resolution](jira-closure.jpg)

Jira retained **Completed** and **Fixed** after the ticket was reloaded.

## Scope and limitations

The final check verified domain authentication from the lab server. An interactive sign-in from a separate workstation was outside the setup.
