# jejakdata

Check **your own** data footprint — email, phone number, username — through
lawful, public means. Zero dependencies, targets are masked in reports.

> **Only check your own data.** This tool does not access loan-app (pinjol)
> databases or leaked-data dumps, and it never shows other people's personal
> data. Checking someone else's data without consent can violate Indonesia's
> Personal Data Protection Law (UU PDP).

```bash
pip install jejakdata
jejakdata email you@gmail.com        # format, provider, DNS, risk score
jejakdata hp 081234567890            # normalize +62, detect operator, masked
jejakdata username yourname          # public profile pages on 10 platforms
jejakdata panduan --lang id          # lawful steps if your data was misused
jejakdata hp 081234567890 --json     # machine-readable, for scripts/CI
```

## What it does

- **email** — format validation, disposable-domain detection, known-provider
  and DNS checks, 0–100 risk score.
- **hp** — Indonesian mobile normalization (`08…`, `62…`, `+62…`), operator
  detection from prefix, number always masked in the report.
- **username** — checks whether a public profile page exists on GitHub,
  GitLab, Instagram, Threads, X, TikTok, YouTube, Reddit, Telegram, and
  Pinterest. Network failures are reported as "unverified", never guessed.
- **panduan** — official steps if your identity was misused: SLIK OJK credit
  history (idebku.ojk.go.id), OJK consumer line 157, aduankonten.id,
  fintech freeze requests, police report, password + 2FA hygiene.

Reports in English or Indonesian (`--lang id`), `--json` output, exit code 1
when the score is below 50.

## Example

```console
$ jejakdata hp 081234567890 --lang id
jejakdata hp: +6281***890
Score: 100/100

[OK ] Operator terdeteksi dari prefix: Telkomsel

Jangan pernah bagikan kode OTP; daftar hanya di layanan tepercaya.
```

## License

MIT — Zainal Nuzuli, indie developer from Bogor, Indonesia.
