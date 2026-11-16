# Writeup: The Shape of a Query

| Property | Value |
| :--- | :--- |
| Category | Web |
| Points | 97 |
| Official verification | Correct |

## Vulnerability

The GraphQL API exposes a `team.members` relationship from the authenticated user's profile. Authorization is not enforced at the member-field level, so a normal member can request another member's `privateNotes`, including the administrator's note.

## Exploitation

After exchanging the challenge token for an application session, query the current user's team and request the sensitive fields on each member:

```graphql
query {
  me {
    team {
      members { id username role privateNotes }
    }
  }
}
```

The response contains a member with role `ADMIN`; that member's `privateNotes` contains the flag. The executable reproduction is [`../solver/solve.py`](../solver/solve.py). It reads the contest cookie from the local CTF toolkit config, obtains the per-challenge token, exchanges it for the application session, and performs the GraphQL query. It never prints the cookie or challenge token.

## Flag and verification

```text
POCTF{81.930.VPSOBBC3TVDN2EXZ.GNBKEASQKRFIQDI67CM77XJELM}
```

The official portal returned HTTP 200 with `correct: true` and `Correct.`. The same flag was reproduced by running `python3 solver/solve.py` against the live challenge.
