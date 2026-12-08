# First-line IT support lab | Windows account lockout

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

![Terminal output showing the test account, successful logon event 4624, unlocked status and zero failed attempts](active-directory-verification.jpg)

*Final Active Directory check. The timestamp is displayed in the lab server’s local time.*

![Cropped Jira internal note describing the reset, successful authentication and test scope](jira-verification-note.jpg)

*The internal verification note saved on Jira incident `ITSL-1`.*

![Jira issue ITSL-1 showing Completed status and Fixed resolution](jira-closure.jpg)

*The Jira status and resolution after reloading the ticket.*

## Scope

The final check verified domain authentication from the lab server. An interactive sign-in from a separate workstation was outside the setup.
