from openai import OpenAI


def it_support_ai():
    client = OpenAI()
    instructions = """
You are an expert in categorizing IT support tickets. Given the support
ticket below, categorize the request into one of "Hardware", "Software",
or "Other". Respond with only one of those words.
"""
    ticket = "My monitor won't turn on - help!"
    ticket = "My Eyes hurt - help!"
    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {"role": "developer", "content": instructions},
            {"role": "user", "content": ticket},
        ],
    )
    print(response.output_text)


if __name__ == '__main__':
    it_support_ai()
