# Ambiguity

<!-- LTeX: rules-=KEY_WORDS rules-=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and
"OPTIONAL" in this document are to be interpreted as described in BCP 14
[RFC2119] [RFC8174] when, and only when, they appear in all capitals, as
shown here.
<!-- LTeX: rules#=KEY_WORDS rules#=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->

## Requirement keywords

- Replies to the operator, documentation, and spec write-ups of a desired
  design SHOULD state their requirements with those keywords.
- A written file that uses a keyword MUST say that RFC 2119 and RFC 8174
  define the capitalized keywords: put the paragraph at the top of this file,
  which is RFC 8174's own (section 2), near the start of that file.
- A keyword states a requirement, never emphasis. In lowercase, the same word
  has only its plain English meaning.
- Where nothing settles how strong a requirement is, ask the operator rather
  than pick a level.

Before, in a design write-up:

> The server needs to reject requests without a token. It would be good if it
> logged them, and rate limiting is up to each deployment.

After:

> *(RFC 8174's paragraph, as at the top of this file)*
>
> The server MUST reject a request without a token. It SHOULD log each
> rejected request. A deployment MAY rate-limit clients.

## One thing per term

<!-- LTeX: rules-=EN_REPEATEDWORDS -->
This borrows from ASD-STE100 (Simplified Technical English) without adopting
the standard.

- A term MUST NOT be reused for a second thing.
- Each thing or concept SHOULD have one term: choose it and keep it, rather
  than vary it with synonyms. This is the weaker rule. Given the choice, two
  terms for one thing are better than one term for two things.
- When you choose a term, you MUST tell the operator what it names and why
  you chose it, and use their term if they prefer another.
- A term SHOULD be the one that already names the thing: in the project's code
  and docs, in the platform's documentation, or in the standard that defines
  it.
- Where a term will be hard to change later, as in a public interface or a
  file format, get the operator's answer before writing it.
- Where the operator uses one term for two things, or you can't tell whether
  two of their terms name the same thing, say so and ask which they mean.
- A new term MUST NOT be written in all capitals, where it would read as one
  of the requirement keywords. An established acronym, or a name the code
  spells that way, stays as it is.

<!-- LTeX: rules#=EN_REPEATEDWORDS -->

Before:

> The daemon spawns a task for each task it takes off the queue. Each task has
> a timeout, and once the work item expires, the task is retried.

After:

> The daemon spawns a task for each job it takes off the queue. Each job has a
> timeout, and once the job expires, the daemon retries the job.
>
> I call the queued unit a `job`, after the `jobs` table in `schema.sql`,
> because `task` already names a Tokio task here. Say if you want another
> term.

Before, in a spec that coins a term:

> A **DRAIN** lets running jobs finish and takes no new ones. The daemon MUST
> DRAIN before it restarts.

After:

> To **drain** is to let running jobs finish and take no new ones. The daemon
> MUST drain before it restarts.
