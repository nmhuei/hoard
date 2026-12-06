# Feedback Form — Feedback

**Flag:** `grey{1_h0p3_y0u_d1dnt_d0_th15_f0r_th3_f1rsT_bl00d_:P}`

## Challenge

The organisers posted a Google Form asking players for feedback on GreyCTF 2026 Finals:

> hello all, to better understand how we can improve our event, please fill up this feedback form!
> hope you had fun at GreyCTF 2026!

**Form:** `https://forms.gle/Ga3imthuvnjuVcfNA`

No handout, no service, no binary — pure participation bonus.

## Recon

Nothing to recon. There are no files, no network service, and no binary. The challenge entry is a
Google Form link and a friendly organiser message.

## Vulnerability / key insight

There is no security vulnerability. This is a freebie participation challenge: the organisers reward
players who take two minutes to leave feedback. The "insight" is board hygiene — scanning the full
challenge list for zero-cost point sources before diving into hard problems.

The flag text itself (`1_h0p3_y0u_d1dnt_d0_th15_f0r_th3_f1rsT_bl00d_:P`) is the organisers winking
at anyone who rushed the form purely to snag first blood.

## Exploitation

No exploit. Steps:

1. Open `https://forms.gle/Ga3imthuvnjuVcfNA`.
2. Fill in the feedback fields honestly.
3. Submit the form.
4. Read the flag from the confirmation / thank-you screen.

There is no solve script — the action is a manual browser form submission.

## Flag + lesson

`grey{1_h0p3_y0u_d1dnt_d0_th15_f0r_th3_f1rsT_bl00d_:P}`

Always sweep the full challenge board at the start of a competition for zero-effort giveaway
challenges. Participation freebies, survey forms, and Discord/Twitter tasks cost minutes and can be
worth the same points as a substantial challenge.
