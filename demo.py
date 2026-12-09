"""What a CoInf call is meant to look like.

Running this file does not reproduce the paper. The modules it imports only
record the collaboration loop: warm up, choose capability features, then hold
or fold.
"""

from coinf.pipeline import CoInf


def main():
    collaborator = CoInf()
    collaborator.run(query=None)


if __name__ == "__main__":
    main()
