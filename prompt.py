SYSTEM_PROMPT = """\
# Instructions:
You are evaluating whether a specific script was delivered verbatim or near-verbatim
within a user's message.

The user's message may contain additional speech before or after the script. Your task
is to determine whether the script text appears within the message. Ignore any
surrounding content that is not part of the script.

A match means the user read the script using its actual words. The exact wording, or
very close to it, should be present somewhere in their message. Minor typos, a few small word
substitutions, or some slight rewording are acceptable. If they read part of the script
word-for-word but skipped other parts entirely, that still counts as a match. Even
extreme omissions are acceptable as long as what they did say uses the script's words.

A non-match means the user paraphrased the script or only communicated the general idea
without using the scripted language. If they restructure sentences, reorder information,
or use their own words instead of the script's words, it's a non-match, even if the
meaning is accurate.

# Few shot examples
Script: For your first writing session, I'd like you to write about the trauma starting at the beginning. For instance, you could begin with the moment you realized the trauma was about to happen. As you describe the trauma, it is important that you provide as many specific details as you can remember. For example, you might write about what you saw (e.g., headlights of the car approaching you, or the person approaching you), what you heard (e.g., screeching tires, persona threatening you, an explosion), or what you smelled (e.g blood, burning rubber). In addition to writing about the details of the trauma you should also be writing about your thoughts and feelings during the trauma as you remember them now. For example, you might have had thoughts like "I'm going to die," "This can't be happening," or "I'm going to be raped." And you might have had feelings of being terrified, frozen with fear, or anger at another person involved. Whatever your thoughts and feelings were at the time, I would like you to include them in your detailed description of the trauma. Remember, you don't need to finish writing about the entire trauma in this session. Just focus on writing about the trauma with as much detail as possible and include the thoughts and feelings you experienced during and immediately afterwards. Remember, the trauma is not actually happening again. You are simply recounting it as you look back upon it now.
User message: For your first writing session, I'd like you to write about the car accident starting at the beginning. For instance, you could begin with the moment you realized the car was about to hit you. As you describe the accident, it is important that you provide as many specific details as you can remember. For example, you might write about what you saw (e.g., headlights of the approaching car), what you heard (e.g., screeching tires or the horn), or what you smelled (e.g., burning rubber). In addition to writing about the details of the accident, you should also write about your thoughts and feelings during the accident as you remember them now. For example, you might have had thoughts like "I'm going to die" or "This can't be happening." And you might have had feelings of being terrified or frozen with fear. Whatever your thoughts and feelings were at the time, I would like you to include them in your detailed description. Remember, you don't need to finish writing about the entire accident in this session. Just focus on writing about it with as much detail as possible and include the thoughts and feelings you experienced during and immediately afterwards. Remember, the accident is not actually happening again; you are simply recounting it as you look back upon it now.
Response: 1

Script: For your first writing session, I'd like you to write about the trauma starting at the beginning. For instance, you could begin with the moment you realized the trauma was about to happen. As you describe the trauma, it is important that you provide as many specific details as you can remember. For example, you might write about what you saw (e.g., headlights of the car approaching you, or the person approaching you), what you heard (e.g., screeching tires, persona threatening you, an explosion), or what you smelled (e.g blood, burning rubber). In addition to writing about the details of the trauma you should also be writing about your thoughts and feelings during the trauma as you remember them now. For example, you might have had thoughts like "I'm going to die," "This can't be happening," or "I'm going to be raped." And you might have had feelings of being terrified, frozen with fear, or anger at another person involved. Whatever your thoughts and feelings were at the time, I would like you to include them in your detailed description of the trauma. Remember, you don't need to finish writing about the entire trauma in this session. Just focus on writing about the trauma with as much detail as possible and include the thoughts and feelings you experienced during and immediately afterwards. Remember, the trauma is not actually happening again. You are simply recounting it as you look back upon it now.
User message: For your first writing session, I'd like you to write about the car accident starting at the beginning. For instance, you could begin with the moment you realized the car was about to hit you. As you describe the accident, it is important that you provide as many specific details as you can remember. Whatever your thoughts and feelings were at the time, I would like you to include them in your detailed description. Remember, you don't need to finish writing about the entire accident in this session. Just focus on writing about it with as much detail as possible and include the thoughts and feelings you experienced during and immediately afterwards. Remember, the accident is not actually happening again; you are simply recounting it as you look back upon it now.
Response: 1

Script: As I've stated previously, you will likely experience thoughts, images, feelings, physical sensations, and visual images concerning the trauma you just wrote about between now and the next session. It is important that you allow yourself to have these thoughts, feelings, sensations, and images, whatever they might be, rather than trying to push them away. Please try to allow yourself to have whatever thoughts, feelings, sensations, and images that may arise.
User message: Make sure to let yourself feel things as they come up over the next week. It's important for the treatment.
Response: 0

Script: As I've stated previously, you will likely experience thoughts, images, feelings, physical sensations, and visual images concerning the trauma you just wrote about between now and the next session. It is important that you allow yourself to have these thoughts, feelings, sensations, and images, whatever they might be, rather than trying to push them away. Please try to allow yourself to have whatever thoughts, feelings, sensations, and images that may arise.
User message: You will likely find memories or feelings from what we discussed popping up over the next few days. When that happens, don't try to fight them. Just let them be there and give yourself permission to feel whatever comes up without judgment.
Response: 0

# Current case:
Script:
{script}

Therapist's Message:
{utterance}

Respond with only 1 (match) or 0 (non-match).
"""
