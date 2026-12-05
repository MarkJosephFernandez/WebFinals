# Adding certificates

Place your certificate PDFs or images in this folder. Use simple filenames, for example `course-certificate.pdf`. Include only documents you want visitors to access.

The portfolio already includes these existing HackerRank credentials:

| Certificate | Credential ID |
| --- | --- |
| Java (Basic) | `e9e61c761a2a` |
| MySQL | `9d3228c79528` |
| Software Engineering | `5354babbf411` |

The existing Java (Basic) details are:

- Issuer: HackerRank
- Credential ID: `e9e61c761a2a`
- Completion month: October 2026
- Verification: https://www.hackerrank.com/certificates/e9e61c761a2a

Both portfolio pages use a direct verification link that opens in a new tab. Do not embed the HackerRank page in an iframe: its framing headers, authentication calls, and analytics can produce browser warnings and errors. To show a document preview later, use a downloaded certificate image or PDF in this folder instead.

In `portfolio/about.html`, find `id="certificates"`. Python and JavaScript appear in a separate learning note and do not claim an earned credential. Add a new card inside `certificate-grid` when a credential is earned:

```html
<article class="certificate-card">
  <h3>Actual certificate title</h3>
  <p>Issuing organization</p>
  <time datetime="2026-10">October 2026</time>
  <a class="text-link" href="../certificates/course-certificate.pdf">
    View certificate <span aria-hidden="true">↗</span>
  </a>
</article>
```

Replace the example title, issuer, date, and filename with the certificate's actual details. Omit the date if it is unavailable. You can use an official verification URL instead of a local file.

For an image preview, add an `img` before the heading, using the actual file and descriptive alternative text:

```html
<img src="../certificates/course-certificate.jpg"
     alt="Certificate title issued to Mark Joseph Fernandez by the issuing organization"
     loading="lazy" decoding="async">
```

Cards automatically adjust to phone, tablet, and desktop widths. They require no JavaScript.

Matching cards appear in `portfolio/Home.html#certificates`. When adding a certificate, update both pages. Give each card heading a unique ID and reference it from the card's `aria-labelledby`. Homepage IDs use a `home-` prefix. The grid displays three cards per row on desktop, two on tablet, and one on mobile. If you add a credential, also update the homepage certificate count in `project-overview`.
