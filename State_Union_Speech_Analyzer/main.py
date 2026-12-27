import re
from collections import Counter
from pathlib import Path

def analyze_speech(filename):

    try:

        project_folder = Path(__file__).resolve().parent
        speech_path = project_folder / filename

        with open(speech_path, "r", encoding="utf-8") as file:
            text = file.read()

        if not text.strip():
            print("Error: The speech file is empty.")
            return

        words = re.findall(
            r"\b[\w]+(?:['’\-][\w]+)*\b",
            text.lower()
        )

        word_count = len(words)

        character_count = len(text)
        characters_without_spaces = len(
            re.sub(r"\s", "", text)
        )

        average_word_length = (
            sum(len(word) for word in words) / word_count
        )

        sentences = [
            sentence.strip()
            for sentence in re.split(r"[.!?]+", text)
            if sentence.strip()
        ]

        sentence_count = len(sentences)

        average_sentence_length = (
            word_count / sentence_count
            if sentence_count > 0 else 0
        )

        word_frequency = Counter(words)

        unique_words = set(words)

        longest_words = sorted(
            unique_words,
            key=lambda word: (-len(word), word)
        )[:10]

        print("\n" + "=" * 55)
        print(" STATE OF THE UNION SPEECH ANALYZER")
        print(" John F. Kennedy - January 11, 1962")
        print("=" * 55)

        print("\nSPEECH STATISTICS")
        print("-" * 55)

        print(f"Total words: {word_count}")
        print(f"Total characters: {character_count}")
        print(f"Characters without spaces: {characters_without_spaces}")
        print(f"Total sentences: {sentence_count}")
        print(f"Average word length: {average_word_length:.2f}")
        print(f"Average sentence length: {average_sentence_length:.2f}")

        print("\nTOP 10 LONGEST WORDS")
        print("-" * 55)

        for index, word in enumerate(longest_words, start=1):
            print(f"{index}. {word} ({len(word)} characters)")

        print("\nTOP 20 MOST FREQUENT WORDS")
        print("-" * 55)

        for word, frequency in word_frequency.most_common(20):
            print(f"{word:<20} {frequency}")

        report_path = project_folder / "analysis_report.txt"

        with open(report_path, "w", encoding="utf-8") as report:

            report.write("STATE OF THE UNION SPEECH ANALYSIS\n")
            report.write("John F. Kennedy - January 11, 1962\n")
            report.write("=" * 55 + "\n\n")

            report.write(f"Total words: {word_count}\n")
            report.write(f"Total characters: {character_count}\n")
            report.write(
                f"Characters without spaces: {characters_without_spaces}\n"
            )
            report.write(f"Total sentences: {sentence_count}\n")
            report.write(
                f"Average word length: {average_word_length:.2f}\n"
            )
            report.write(
                f"Average sentence length: {average_sentence_length:.2f}\n"
            )

            report.write("\nTOP 10 LONGEST WORDS\n")

            for word in longest_words:
                report.write(f"{word} ({len(word)} characters)\n")

            report.write("\nCOMPLETE WORD FREQUENCY DISTRIBUTION\n")

            for word, frequency in sorted(word_frequency.items()):
                report.write(f"{word}: {frequency}\n")

        print("\n" + "=" * 55)
        print("Analysis completed successfully!")
        print("Full report saved as analysis_report.txt")
        print("=" * 55)

    except FileNotFoundError:
        print(f"Error: Could not find the file '{filename}'.")

    except OSError as error:
        print(f"File error: {error}")

if __name__ == "__main__":

    print("Welcome to the State of the Union Speech Analyzer!")

    speech_file = "Kennedy_1962.txt"

    analyze_speech(speech_file)