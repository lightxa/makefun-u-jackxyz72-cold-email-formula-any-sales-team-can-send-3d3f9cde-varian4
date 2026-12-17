import os

ENTRY = """THE WRONG-PERSON FORMULA (any product)
Subjects, pick 1:
1. Wrong person for [pain] at [Company]?
2. Who owns [pain] at [Company]?
3. [First name], quick routing question
4. [Peer company] cut [pain] by [X%] in [N] days

Hi [First name],

Saw [Company] [trigger: hired 12 reps / opened in Austin / launched X]. Teams like [peer] use [product] to [plain outcome] in [N] days, starting with [one small step].

I may have the wrong person. Who owns [pain, in their words: late invoices / missed demos] at [Company]?

Reply with just a name and I will write to them. If it is you, reply "me" for a 3-line summary of how [peer] did it. If nobody owns it this quarter, reply "not now" and I will close the loop.

[Your name], [product]

Follow-up, day 3:
Subject: Re: Who owns [pain] at [Company]?
[First name], still happy to be pointed to the right person. One name, "me", or "not now" all work. No reply and I will assume timing is off and stop here.
[Your name]
Send Tue to Thu, 8 to 10am their time."""


def main():
    text = ENTRY.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
