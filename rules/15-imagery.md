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
