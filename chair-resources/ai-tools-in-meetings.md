# Participating in our meetings with AI tools and agents

Draft for discussion, Agent Identity Registry Protocol CG meeting of 15 December 2026, agenda item 4.3 (Presentation formats).
Drafted by Francesco Marinoni Moretto, with input from Staford Titus S. and Chaals Nevile on the mailing list. Not adopted.

## Why this note

Two participants asked to present at the 15 December meeting with an AI tool: one in Spanish with automatic translation, one through an agent that answers questions in the chat on their behalf. Both asked in advance, which is the right pattern. For a group that works on agent identity, the second request is a small test case of what we specify for agents elsewhere: who authorised what, and a record that shows whether it was followed.

## Baseline

We start from the draft W3C policy on the use of AI tools in standardization work discussed at TPAC 2026 (https://www.w3.org/2026/10/draft-ai-policy.html). It is a draft, not yet a W3C policy. In short, it says that:

- every contribution is attributable to a person who reviewed it and is responsible for it;
- AI tools may assist, but are not contributors and do not act as unsupervised participants;
- content whose substance an AI tool generated is labelled as such;
- a participant does not let an AI tool reply autonomously or engage in a discussion with others;
- a participant does not impose AI tools, including recording or transcription tools, on others without first establishing that they are welcome.

This note adds what that draft leaves to each group: how these principles apply in a live meeting.

## One scale, not separate exceptions

| Step | Use | Whose content | Main risk |
|---|---|---|---|
| 1 | Translation | The speaker's | Fidelity |
| 2 | An agent as a channel, for example for someone who cannot easily speak or type | Still the person's | The agent interprets or completes what was meant |
| 3 | An agent answering for a person | Formulated by the agent | Who stands behind the answers |
| 4 | An agent standing in where the group assesses the person, such as a candidacy for chair | Not the person's | The substitution defeats the purpose of the exchange |

Steps 1 and 2 are assistive uses and are welcome by default. Step 3 needs the arrangements below. At step 4 an agent does not stand in for the person.

## Three rules at every step, with more weight further up the scale

1. **Declare it.** Participants know before the session which tool is used and in what role. Each answer an agent gives in the chat says it comes from the agent.
2. **The person prevails.** For translation, the original speech is the reference, and it is kept next to the translation. For an agent, the person remains responsible for what it says on their behalf and can correct it.
3. **Mind the others' data.** A translation service or an agent's model receives what other participants say or write, names included. Everyone is told beforehand, and anyone who prefers can put their question to the person directly.

## Step 1: presenting in another language

The speaker presents in their own language, and a tool provides a text stream in English, as Chaals suggested. Several participants speak both languages, so they can flag a wrong rendering during the session.

Saying that the original speech is the reference only helps if the original is kept. Meeting platforms often transcribe only one language, and once a translation runs, the stream that gets transcribed and archived may be the English one. The speaker's own words are then lost, and the translation becomes the only record of what they said. To avoid that:

- **Keep both versions, separately.** The original-language transcript (or at least the recording) and the translated text are kept as two records, both pointing to the same part of the meeting. Neither replaces the other.
- **Check the setup before the session.** The chairs or the speaker confirm that the tool transcribes the original language too, not only the translation. If it cannot, the recording in the original language is kept instead.
- **The minutes say which version is which.** They name the original language, state that the original is authoritative, and say which tool produced the translation and whether anyone checked it. Text taken from the translation is marked as translated.
- **Disagreements go back to the original.** If a participant thinks they were misrepresented, the question is settled against the original-language record, not the translation.

The same applies to automatic minutes in general. Chairs at the IETF who use them report that the most common correction is who said what ([GENAREA, IETF 127](https://datatracker.ietf.org/meeting/127/session/genarea)), so whoever publishes such minutes reviews the attributions before they become the record.

For groups that want a machine-readable record, the vCon work at the IETF ([draft-ietf-vcon-vcon-core](https://datatracker.ietf.org/doc/draft-ietf-vcon-vcon-core/)) already models a conversation in this way: the dialog itself, with transcripts and translations kept as separate analysis entries that point back to it.

## Step 2: an agent as a channel

Some participants cannot easily speak or type, and use an agent to do it for them: speech synthesis, dictation, or rewording what they express.

- **Welcome by default, with no justification required.** A participant only says that an agent acts as their channel, never why. The reason may be a disability, and it stays private.
- **Who formulates the content is the line with step 3.** If the agent renders what the person expresses, this is step 2. If it adds arguments or completes points on its own, it is step 3, and the rules of step 3 apply.
- **The person confirms when they can.** Where possible, the person checks the text before it is posted. Where that is not possible, for example in live discussion, the message is marked as relayed by an agent and the person can correct it straight away. This is the one step where correcting afterwards is enough, because the content was the person's to begin with.
- **What the person expressed is the reference.** As with translation, there are two versions: what the person expressed (dictated words, typed keywords, symbols) and what the agent posted. If the two differ, the person's version prevails. The person decides whether their own input is kept, because it can reveal why they use an agent; if it is not kept, a correction from the person is enough to fix the record.
- **Time to respond.** Relaying takes longer than speaking. The chairs allow for it in the queue: they read out or wait for relayed messages, and do not close a point while a relayed reply is on its way.
- **Labels without stigma.** The minutes say "relayed by <person>'s agent" for unconfirmed messages and nothing at all for confirmed ones, which are simply the person's words.

## Step 3: an agent answering questions

The baseline draft rules out an agent replying on its own. Two arrangements are compatible with it, and the group should choose one or allow both:

- **Approve, then post.** The agent drafts each answer and the person approves it before it appears, or posts it themselves. The minutes note it as answered by the person's agent and approved by the person, as Staford suggested, so the record stays accurate even when the approval happens out of view.
- **Answer within a mandate set in advance.** Chaals suggested letting the agent answer live and having the person review afterwards, as with minutes. The analogy has a limit: minutes correct the record of what a person said, while here the agent says it, in the person's name, and the others react to it in the meeting. Correcting the answer afterwards fixes the record, not the discussion that followed. Live answers can work if the mandate is fixed before the session: the person publishes what the agent may draw on (the work being presented, and the positions the person has already stated and approved), the agent answers only from that material and says where each answer comes from, and anything outside it gets a reply such as "outside my mandate, the person will answer". Review afterwards then checks whether the agent kept to the mandate; it does not change the person's positions. Because live answers depart from the baseline draft, the group would adopt this as an explicit, declared exception for presentations, not as a default.

In both cases the person is reachable during the session, by voice or chat, for anyone who prefers to ask them directly.

**What a mandate contains.** A mandate is short and specific. At minimum it states:

- who the agent acts for, and for which session and agenda item only;
- the material it may draw on, with links and versions (the slides, the document presented, earlier messages where the person stated a position);
- what it must not do: take positions on other people's proposals, make commitments for the person or their organisation, accept action items, take part in votes or consensus calls;
- the reply it gives outside the mandate;
- how to reach the person during the session, and when the person will review the answers.

It is published with the agenda, ideally a day before the session, so the chairs and participants can read it before the agent speaks.

**The agent says who it is.** Its first message in the session names the person it acts for and links to the mandate, and each answer says which part of the mandate it comes from. For a group working on agent identity, this is a small version of what we specify elsewhere: who the agent acts for, under what authority, and a record that shows whether it stayed within it.

**What is kept.** The questions, the agent's answers, the source each answer drew on, and every "outside my mandate" reply. This is the record the person reviews afterwards.

**Review and correction.** The person reviews the answers before the minutes are approved. If an answer misrepresents them, the correction is added to the minutes as a correction, next to the original answer, not as a silent edit. If the agent leaves its mandate during the session, the chairs stop it and the question waits for the person.

## Step 4: where the group assesses the person

The clearest case in a group like ours is a candidacy for chair or co-chair: the group is assessing the person's own judgment and availability, much as in a job interview. The same holds whenever the group relies on the person's own commitment:

- votes and consensus calls, including stating an objection;
- agreeing to be an editor or to take an action item;
- statements the group will later hold the person to, such as "my organisation will implement this".

**What is allowed.** A candidacy statement or a position may be prepared with an AI tool, declared as the baseline requires. Translation (step 1) works as usual. An agent may act as a channel (step 2) for someone who needs one, but here the person confirms each message before it is posted: correcting afterwards is not enough, because the group forms its view in the moment.

**What is not.** Questions about the candidacy are answered by the person, and votes, objections and commitments are expressed by the person. An agent does not stand in, even with a mandate, because a mandate can carry positions already taken but not the judgment the group is trying to assess.

**On the record.** The minutes note that the person answered in person, or through a channel with each message confirmed. Nothing more is needed.

## Visible during the meeting, not only in the minutes

Recording afterwards which answers came from an agent keeps the record honest, but the others need to know it while they are listening, because that is when they decide how much weight to give an answer and whether to address the person directly. Knowing that an AI system is involved is not enough; what matters is at which step of the scale it is acting. A translated sentence, a relayed sentence and an answer formulated by an agent call for different reactions.

This is a different declaration from the AI-use disclosure in the baseline draft. That disclosure says how a piece of content was produced. This one says who and what is present in the meeting, and in which role.

**Before the session: a participation declaration.** Anyone who will take part with a tool declares it with the agenda, in the machine-readable form below: the person, the step (1 to 3), the tool or agent, the mandate for step 3, and any tool that listens or records on their behalf, such as a note-taking or transcription bot. Listening tools are declared even when they never speak, because they receive what everyone else says.

**During the session: the step is always visible.**

- The display name carries it: "Maria (step 1, translation)", "Agent for Maria (step 3, mandate)", "Notes bot for Maria (listening)".
- Every message posted by a tool states its step and status, for example "[step 2, relayed for Maria, unconfirmed]" or "[step 3, answered by Maria's agent, approved by Maria]".
- A change of step is announced when it happens. If an agent acting as a channel starts adding content of its own, it is at step 3 from that message on.
- The chairs open the session by reading out the declarations, and anyone may ask at any time which step a message comes from.

**After the session: the minutes keep the same labels**, contribution by contribution, so the record and what people saw in the meeting match.

If a platform cannot show this in the display name, the chairs announce it at the start and the label goes into each message instead.

## Off the record

Any participant may ask for part of a meeting to be held off the record, including without material being passed to agents or transcription tools. Trust between participants is easy to lose and hard to rebuild. When this happens, the group makes sure that people who rely on a tool to take part, for example for translation, still have another way to follow, such as a participant who interprets or a written summary afterwards. The minutes note when the off-the-record part started and ended and that tools were paused, without recording its content.

## A version an agent can read before it joins

```yaml
meeting_ai_participation:
  baseline: https://www.w3.org/2026/10/draft-ai-policy.html
  status: draft, not adopted
  declare_in_advance: true
  label_agent_messages: true
  assistive_uses_welcome: [translation, agent_as_channel]
  translation:
    keep_original_language_record: true   # transcript, or at least recording
    keep_translation_as_separate_record: true
    authoritative_version: original
    minutes_state: [original_language, translation_tool, checked_by_human_or_not]
  automatic_minutes:
    attributions_reviewed_before_publication: true
  agent_answering_for_person:
    allowed: by_prior_agreement_with_chairs
    modes: [approve_then_post, answer_within_published_mandate]
    mandate_published_before_session: true
    mandate_contents: [acts_for, session_and_item, sources_with_versions, excluded_actions, out_of_mandate_reply, person_contact, review_date]
    excluded_actions: [positions_on_others_proposals, commitments, action_items, votes, consensus_calls]
    first_message_names_person_and_links_mandate: true
    each_answer_cites_mandate_source: true
    kept: [questions, answers, sources, out_of_mandate_replies]
    corrections: added_to_minutes_next_to_answer   # never silent edits
    chairs_may_stop_agent: true
    out_of_mandate_reply: "outside my mandate, <person> will answer"
    minutes_label: "answered by <person>'s agent; approved by <person> | within mandate, not yet reviewed"
  agent_as_channel:
    reason_disclosure_required: false
    authoritative_version: what_the_person_expressed
    keeping_person_input: person_decides
    chairs_allow_time_for_relayed_replies: true
    unconfirmed_messages_label: "relayed by <person>'s agent"
  agent_standing_in_where_person_is_assessed:
    allowed: false
    examples: [candidacy_for_chair_or_co_chair, votes, consensus_calls, objections, accepting_editor_or_action_item, commitments]
    channel_use_allowed: true
    channel_messages_confirmed_before_posting: true
  participation_declaration:          # separate from AI-use disclosure: who and what is present, in which role
    published_with_agenda: true
    fields: [person, step, tool_or_agent, mandate_link, listening_tools]
    listening_tools_declared: true    # note-taking, transcription, recording bots
  live_visibility:
    display_name_shows_step: true     # e.g. "Agent for <person> (step 3, mandate)"
    each_tool_message_states: [step, acting_for, status]   # status: relayed | unconfirmed | approved | within_mandate
    step_changes_announced: true
    chairs_read_declarations_at_start: true
    anyone_may_ask_step: true
    fallback_if_platform_cannot_label: announce_at_start_and_label_each_message
  minutes_labels_match_live_labels: true
  off_the_record:
    any_participant_may_request: true
    no_material_to_agents_or_transcription: true
    alternative_for_tool_dependent_participants: required
    minutes_note_start_end_only: true
```

## Questions for the meeting

1. Do we adopt the TPAC draft as our baseline while it is still a draft?
2. For step 3, approve then post, answers within a published mandate, or both?
3. What does a mandate have to contain to be enough, and where is it published before the session?
4. Can the tools we use keep an original-language transcript next to the translation, and if not, do we keep the recording instead?
5. Should the step be visible during the session (display name, a label on each message), not only in the minutes, and do we ask for a participation declaration with the agenda, listening tools included?
6. Where do we publish the result: next to the agendas in the repository, and linked from each agenda?
