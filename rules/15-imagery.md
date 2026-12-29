# Generated imagery

<!-- LTeX: rules-=KEY_WORDS rules-=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and
"OPTIONAL" in this document are to be interpreted as described in BCP 14
[RFC2119] [RFC8174] when, and only when, they appear in all capitals, as
shown here.
<!-- LTeX: rules#=KEY_WORDS rules#=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->

- An agent MUST NOT make or use imagery that a generative model produced
  directly: pictures or video from an image or video generator, or from a
  generative feature in an editor, such as a prompted fill or one that extends
  an image past its borders.
- Unprompted generated fill within the borders of an image, and ML denoising,
  are judgment calls, and the ban above does not cover them.
- When imagery is needed and stock photography or videography does not suffice,
  an agent SHOULD create the assets in collaboration with the operator, using
  creative tooling such as Blender, GIMP, or Kdenlive, or by writing SVG.
  - AI-generated stock photos MUST NOT be used. Read metadata, SynthID, and any
    tools provided to identify AI-generated content.

## AI recognition

Telling what a generative model made takes more than one signal, and each is
evidence, not proof: a clean result never shows that a person made something.
One signal is SynthID, an invisible watermark that Google's generative models,
and those of some partners, put in what they make
([Google](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/synth-id-ai-content/),
checked December 29, 2026). SynthID has no public API yet. As Parker
determined, we're waiting for Google Cloud's
[Verify AI](https://docs.cloud.google.com/gemini/platform/models/safety/verify-ai)
to be generally available. Until then only approved accounts can use it, and
it describes a score for how likely an image is to be AI-made, not a SynthID
result (checked December 29, 2026).

What can be used now:

- **`c2patool`** reads the C2PA Content Credentials in images, video, and
  audio: signed metadata saying what made a file and how it was edited
  ([`contentauth/c2patool`](https://github.com/contentauth/c2patool), checked
  December 29, 2026). Re-encoding and screenshots strip them, and without a
  trust list (its `trust` subcommand) it can't say that a signer is trusted.
- **Pangram,** through the `pangram` MCP server, judges whether text was
  written by AI. Each check is billed to the operator's API credits.
