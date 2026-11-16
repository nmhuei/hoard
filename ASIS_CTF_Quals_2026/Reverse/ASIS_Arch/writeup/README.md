# Writeup: ASIS Arch

| Property | Value |
| :--- | :--- |
| **Category** | `Reverse` |
| **Points** | `34` |
| **Author** | `-` |
| **Solves** | `203` |

---

## 📝 Challenge Overview

<h1>ASISARCH</h1>
<p>We recovered a custom CPU emulator binary and a secure ROM image.
The architecture does not appear in any public manual. Recover the ISA, reverse the verification logic, and find the correct flag from new <a href="/tasks/ASIS-Arch_2671a9f8046f73ecbbaa579a1daca1819e975772.txz"><strong>ASIS Arch</strong></a>.</p>
<p>Run it as:</p>
<pre><code class="language-sh">chmod +x qemu-asisarch
./qemu-asisarch -M asisboard -kernel challenge.rom -nographic
</code></pre>
<p>Flag format: <code>ASIS{...}</code></p>


---

## 🔍 Reconnaissance & Vulnerability Analysis

- Target Connection: `-`
- Category: `Reverse`
- Key observations & vulnerability hypothesis:
  *(Document reverse engineering, source code review, or protocol analysis here)*

---

## 💻 Exploitation Strategy & PoC

Exploit script is located at [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py
```

---

## 🚩 Flag

- Status: `- [ ] Solved`
- Flag: `FLAG{...}`
