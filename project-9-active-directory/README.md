# Active Directory and Windows Server operations

[Back to portfolio](../README.md) · [Illustrated case study, 5 pages](Salim-Lab.pdf)

**Can a team change a person's job without leaving their old access behind?** I used a fictional company to test that question, from a new starter's first sign-in to their last day. I also tested how to detect a stalled monitoring job and recover shared files.

| Area | Recorded result |
| --- | --- |
| Identity | 20 fictional employees matched their assigned groups across six departments |
| File permissions | 18 operations allowed and 66 blocked as planned |
| Recovery | Eight restored files matched their original contents and permissions |
| Automation | All 18 health checks passed in the recorded run |

**Environment** · Hyper-V, Windows Server 2025 Core, Active Directory, Group Policy, PowerShell and Windows security logs.

**Evidence** · These are selected report excerpts from a guided home lab. The figures describe individual test runs. Private logs and account records stay offline.

## People and access

What happens when someone changes jobs?

### Phases 1 and 2 | Build a fictional company

Active Directory is the company address book for sign-ins and access. I organised 20 fictional employees across six departments. All 20 accounts matched the planned groups. The 13 OUs are organisational units, or protected folders, in that directory.

![Build a fictional company](assets/1-2-p1.png)

### Phase 3 | Follow one employee through five tickets

A new hire joined Sales and later moved to Finance. I removed the old Sales access during the move. When the employee left, I disabled the account and kept the record. The reported lockout was already clear when checked.

![Follow one employee through five tickets](assets/3-p1.png)

## Support and monitoring

How can support staff work safely?

### Phase 4 | Limit what the help desk can change

I tested a support role that could reset passwords and unlock accounts for four Sales users. The pilot kept those rights away from 19 other accounts I checked. Windows also recorded changes for later review.

![Limit what the help desk can change](assets/4-p1.png)

### Phase 5 | Check that monitoring runs on its own

The dashboard stopped updating. After the repair, two automatic runs started about 15 minutes apart. Each found 33 events to review. A match is a reason to investigate. It does not prove an attack. A later check also confirmed that DC01 was offering time to the network again.

![Check that monitoring runs on its own](assets/5-repair-p1.png)

## Department files

Could Sales open the Finance folder?

### Phase 6 | Read across the Sales row

Sales could edit its own files and read company documents. A dash means access was blocked, including access to Finance. Each department followed the same rule.

![Read across the Sales row](assets/6-p2.png)

### Phase 6 | Test both sides of the rule

I tried 84 file operations from the lab server. Windows allowed 18 and blocked 66 as planned. The denials were successful tests of the boundaries. A separate employee computer remains a future test.

![Test both sides of the rule](assets/6-p1.png)

## Recovery and risk

Would the files still be usable after a restore?

### Phase 7 | Recover eight files and compare them

All eight files came back with matching contents and permissions. I also checked that the originals stayed intact. This exercise tested file recovery. Restoring the entire directory still needs a separate test.

![Recover eight files and compare them](assets/7-p2.png)

### Phase 8 | Find weaknesses before they cause trouble

The review found five issues. Two still need infrastructure work. The main system and recovery disks share one physical drive, and one server handles both sign-ins and files. A hardware failure could affect both services.

![Find weaknesses before they cause trouble](assets/8-p1.png)

## Security and automation

What changed, and how did I check it?

### Phase 8B | Fix three security weaknesses

At the time of testing, Defender’s threat definitions went from 467 days old to current. The minimum for new domain passwords rose from 7 to 15 characters. I removed two permanent memberships in powerful administrator groups.

![Fix three security weaknesses](assets/8B-p1.png)

### Phase 9 | Automate the daily checks

PowerShell generated account and group reports and checked the server. All 18 health checks passed in the saved run. The 29 accounts include test and disabled accounts. The original company had 20 fictional employees.

![Automate the daily checks](assets/9-p1.png)

## What I would test next

Repeat the access tests from a joined Windows client, separate file services from the domain controller and practise a full directory restore from an independent encrypted backup.
