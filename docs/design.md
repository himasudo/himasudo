# Profile design

The cover is an engineering cross-section. A single trace connects three drawn planes, echoing the jump from applications to runtimes and machines. The HK monogram and serif wordmark establish the identity. Copper marks the decision point in Loopn, the durable write path in kvstore, and a cache lookup in Memory Systems Lab.

## Visual research

The review compared rendered GitHub profiles, product pages, and portfolios. These are the references that informed the design.

| What I studied | References |
| --- | --- |
| Readable introductions and project links | [cassidoo](https://github.com/cassidoo), [sdras](https://github.com/sdras), [Caneco](https://github.com/caneco), [Filip Troníček](https://github.com/filiptronicek), [Leo](https://github.com/leomotors), [Nate Moore](https://github.com/natemoo-re), [Rishit Dagli](https://github.com/rishit-dagli) |
| Personal art direction and illustration | [Martin Heinz](https://github.com/martinheinz), [Waylon Walker](https://github.com/waylonwalker), [Sindre Sorhus](https://github.com/sindresorhus), [SP-XD](https://github.com/SP-XD), [Harsh](https://github.com/harshhh28), [Wakato](https://github.com/nitr0yukkuri), [Nebula](https://github.com/itsnebulalol), [Onimur](https://github.com/onimur) |
| Project showcases, data widgets, and graceful image failure | [Braydon Coyer](https://github.com/braydoncoyer), [DenverCoder1](https://github.com/DenverCoder1), [Anurag Hazra](https://github.com/anuraghazra), [Gautam Krishnar](https://github.com/gautamkrishnar), [Orhun](https://github.com/orhun), [Lizheming](https://github.com/lizheming), [Anmol](https://github.com/anmol098), [Yerdaulet Damir](https://github.com/yerdaulet-damir) |
| Type, spacing, and personal voice | [Antimetal](https://antimetal.com/), [Paco Coursey](https://paco.me/), [Emil Kowalski](https://emilkowal.ski/), [Rauno Freiberg](https://rauno.me/), [Josh Comeau](https://www.joshwcomeau.com/), [Arche's portfolio collection](https://arche.directory/personal-portfolios/developers), [Awwwards](https://www.awwwards.com/) |
| Grids, tokens, and technical storytelling | [Geist](https://vercel.com/geist), [Primer](https://primer.style/), [Vercel](https://vercel.com/), [shadcn/ui](https://ui.shadcn.com/), [Tailscale](https://tailscale.com/), [Fly.io](https://fly.io/), [Turso](https://turso.tech/), [Stripe](https://stripe.com/), [MotherDuck](https://motherduck.com/), [Motion](https://motion.dev/), [React Bits](https://reactbits.dev/) |

Three prototypes were rendered at 390 and 980 pixels before the editorial direction was developed further.

| Criterion | Engineering editorial | Systems observatory | Engineering studio |
| --- | --- | --- | --- |
| Identity and typography | Serif name and an exploded technical drawing made a distinctive pair | Orbital illustration carried the composition, with a smaller title | Monumental sans-serif title and a strong color split |
| Hiring and project hierarchy | Name, role, and project evidence read in order | The visual led and the name appeared near the bottom | Name read quickly and the geometric mark drew attention from the portfolio copy |
| Mobile and accessibility | Stacked layout left room for the name and project labels | Centered title needed reflow and orbital lines became faint at small widths | Strong title legibility, with small secondary text and a bright accent field |
| GitHub compatibility and maintenance | Static geometry and native text, with compact SVGs for small widths | Static rendering worked, with motion needed for the full effect | Static rendering worked, with greater contrast effort across themes |

The first refinement increased the spacing between the compact wordmark lines and differentiated each project figure. The next increased figure text size at tablet widths and gave project links and illustrations consistent spacing.

## Design tokens

| Element | Treatment |
| --- | --- |
| Palette | Light paper `#f7f3eb`, ink `#20241f`, and copper `#a32d20`. Dark paper `#1a1b1a`, ink `#f2eadc`, and copper `#ffa18b`. Full palettes live in `scripts/render_art.py`. |
| Type | Outlined Instrument Serif for the wordmark, system sans for figure labels and native Markdown, system monospace for the handle and code. |
| Layout | A wide split cover with a stacked version for phones. Project diagrams use a common border, grid, and line weights. Compact figures have larger labels. |
| Motion | Still artwork keeps the signal path and all labels visible in every reading mode. |
| Accessibility | Native headings, paragraphs, and links carry the content. Images have alternative text, and figure paths and shapes carry meaning alongside color. |

## Maintenance

Edit the biography and project summaries in `README.md`. Keep the role and project links in Markdown and update the illustration's alternative text when its meaning changes.

Edit the palettes, drawings, or project labels in `scripts/render_art.py`. Run `python3 scripts/render_art.py` and commit the generated SVG changes together with the source. Run `python3 scripts/render_art.py --check` to verify the committed assets. Rendering uses the Python standard library. GitHub serves the committed assets directly.

Check the profile and the repository README when changing markup. GitHub's [documentation for picture elements](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github#adding-an-image-to-suit-your-visitors) describes the supported container. The assets inherit the GitHub theme through the [embedded SVG color scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme#embedded_elements). Test the compact layouts at 320 and 390 pixels, then test tablet and desktop. Click through the repository links and lab demo.

The drawings and icons were made for this profile. The wordmark outlines in `scripts/wordmark.json` are derived from [Instrument Serif](https://github.com/Instrument/instrument-serif), licensed under the [SIL Open Font License](https://github.com/google/fonts/blob/main/ofl/instrumentserif/OFL.txt).
