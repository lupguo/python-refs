from openai import OpenAI


def gpt5fn():
    client = OpenAI()
    prompt = """
Write a bash script that takes a matrix represented as a string with 
format '[1,2],[3,4],[5,6]' and prints the transpose in the same format.
"""
    response = client.responses.create(
        model="gpt-5-nano",
        reasoning={"effort": "medium"},
        input=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    print(response.output_text)


if __name__ == '__main__':
    gpt5fn()
