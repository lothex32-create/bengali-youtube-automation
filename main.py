
import os
import anthropic

client = anthropic.Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"]
)

def create_story():
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=3000,
        messages=[
            {
                "role": "user",
                "content": """
Write an original Bengali moral story for a
Bangladeshi YouTube channel.

Requirements:
- Natural Bangladeshi Bengali
- 1-2 minute narration
- 6-8 short scenes
- Emotional and engaging story
- Strong opening hook
- Clear moral lesson at the end

Format:

TITLE:
[Story title]

SCENE 1:
[Narration]

SCENE 2:
[Narration]

Continue until the final scene.
"""
            }
        ]
    )

    return response.content[0].text


if __name__ == "__main__":
    story = create_story()

    with open("story.txt", "w", encoding="utf-8") as file:
        file.write(story)

    print("Bengali story created successfully!")
