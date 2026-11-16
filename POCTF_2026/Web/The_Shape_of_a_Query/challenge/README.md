# The Shape of a Query

| Property | Value |
| :--- | :--- |
| **Category** | `Web` |
| **Points** | `97` |
| **Solves** | 383 |

## 🔌 Connection / Service
```bash
/challenges/shape-of-query/
```

## 📝 Description

Progress relies on having the right infrastructure to foster collaboration. A frictionless system for the exchange of ideas, integrity-preserving measures, and plenty of backup. There are many platforms on the market for this. Well, I'm developing my own. It's not the best. It's not the fastest. It's not the most resilient. But it is the one that I own the IP rights for, so I'm pushing it hard. Since I have a bevy of CTF player's attention, seems like a good chance to score some free pen testing. Head over to my Collaborative Research Portal and poke around a little. I am most concerned about user security. Last thing we need is for researchers to start meddling with each others' stuff.


## 📦 Files & Resources

*No file attachments associated with this challenge.*

## 🚩 Flag & Solution

- [x] Solved (official submission accepted)

```
POCTF{81.930.VPSOBBC3TVDN2EXZ.GNBKEASQKRFIQDI67CM77XJELM}
```

### Writeup / Notes

The GraphQL API exposes `me.team.members`, including members' `privateNotes` without enforcing field-level authorization. Querying the team membership and requesting each member's `role` and `privateNotes` reveals the administrator's note, which contains the flag. See [`../writeup/README.md`](../writeup/README.md) and [`../solver/solve.py`](../solver/solve.py) for the full explanation and reproducible PoC.
