#include "PGenTerminalLinks.h"

#include "HAL/PlatformProcess.h"
#include "Misc/Paths.h"

namespace PGenTerminalLinks
{
	namespace
	{
		/** Most words a path with spaces may span on each side of the clicked word. */
		constexpr int32 MaxExtraWords = 6;

		bool IsSpace(TCHAR Character)
		{
			return Character == TEXT(' ');
		}

		/** Characters that end a path: quotes, brackets, and the box and bullet glyphs Claude Code draws. */
		bool IsBreak(TCHAR Character)
		{
			if (FChar::IsWhitespace(Character) && !IsSpace(Character))
			{
				return true;
			}
			switch (Character)
			{
			case TEXT('"'):
			case TEXT('\''):
			case TEXT('`'):
			case TEXT('<'):
			case TEXT('>'):
			case TEXT('|'):
			case TEXT('('):
			case TEXT(')'):
			case TEXT('['):
			case TEXT(']'):
			case TEXT('{'):
			case TEXT('}'):
			case TEXT('*'):
			case TEXT('?'):
				return true;
			default:
				break;
			}
			// Box drawing, block elements, geometric shapes (U+2500..U+25FF) and the hook arrow Claude prints before results.
			return (Character >= 0x2500 && Character <= 0x25FF) || Character == 0x23BF;
		}

		bool IsWordChar(const FString& Text, int32 Index)
		{
			return Text.IsValidIndex(Index) && !IsSpace(Text[Index]) && !IsBreak(Text[Index]);
		}

		/** Removes a trailing run of digits after Separator; returns the number, or 0 if the text doesn't end that way. */
		int32 TakeNumberSuffix(FString& Text, TCHAR& OutSeparator)
		{
			int32 Index = Text.Len() - 1;
			while (Index >= 0 && FChar::IsDigit(Text[Index]))
			{
				--Index;
			}
			if (Index < 1 || Index == Text.Len() - 1 || (Text[Index] != TEXT(':') && Text[Index] != TEXT('-')))
			{
				return 0;
			}
			const int32 Number = FCString::Atoi(*Text.Mid(Index + 1));
			OutSeparator = Text[Index];
			Text.LeftInline(Index);
			return Number;
		}

		/** Reads a :line, :line:column or :line-endline suffix off the end of Text. */
		void TakeLineSuffix(FString& Text, int32& OutLine, int32& OutColumn)
		{
			FString Work = Text;
			TCHAR Separator = 0;
			const int32 Last = TakeNumberSuffix(Work, Separator);
			if (Last == 0)
			{
				return;
			}
			if (Separator == TEXT(':'))
			{
				FString Inner = Work;
				TCHAR InnerSeparator = 0;
				const int32 First = TakeNumberSuffix(Inner, InnerSeparator);
				if (First > 0 && InnerSeparator == TEXT(':'))
				{
					Text = Inner;
					OutLine = First;
					OutColumn = Last;
					return;
				}
				Text = Work;
				OutLine = Last;
				return;
			}
			// "-N" is only a line range when a ":line" comes before it; otherwise it is part of the name.
			TCHAR InnerSeparator = 0;
			const int32 First = TakeNumberSuffix(Work, InnerSeparator);
			if (First > 0 && InnerSeparator == TEXT(':'))
			{
				Text = Work;
				OutLine = First;
			}
		}

		void TrimTrailingPunctuation(FString& Text)
		{
			while (!Text.IsEmpty())
			{
				const TCHAR Last = Text[Text.Len() - 1];
				if (Last == TEXT('.') || Last == TEXT(',') || Last == TEXT(';') || Last == TEXT(':') || Last == TEXT('!'))
				{
					Text.LeftChopInline(1);
				}
				else
				{
					break;
				}
			}
		}

		FString Resolve(const FString& Candidate, const FString& BaseDir)
		{
			FString Path = Candidate;
			FPaths::NormalizeFilename(Path);
			Path = FPaths::IsRelative(Path) ? FPaths::ConvertRelativePathToFull(BaseDir, Path) : FPaths::ConvertRelativePathToFull(Path);
			// Keep "D:/" but drop the slash after a folder name, so a folder resolves the same with or without it.
			while (Path.Len() > 3 && Path.EndsWith(TEXT("/")))
			{
				Path.LeftChopInline(1);
			}
			return Path;
		}

		TOptional<FLink> MatchCandidate(const FString& Raw, const FString& BaseDir, TFunctionRef<bool(const FString&)> Exists)
		{
			FString Text = Raw;
			TrimTrailingPunctuation(Text);
			if (Text.IsEmpty() || Text == TEXT(".") || Text.Contains(TEXT("://")))
			{
				return {};
			}

			FLink Link;
			FString WithoutSuffix = Text;
			TakeLineSuffix(WithoutSuffix, Link.Line, Link.Column);
			TrimTrailingPunctuation(WithoutSuffix);
			if (!WithoutSuffix.IsEmpty())
			{
				Link.Path = Resolve(WithoutSuffix, BaseDir);
				if (Exists(Link.Path))
				{
					return Link;
				}
			}

			// A name that really ends in digits, such as "take-2".
			Link = FLink();
			Link.Path = Resolve(Text, BaseDir);
			if (Exists(Link.Path))
			{
				return Link;
			}
			return {};
		}
	} // namespace

	TOptional<FLink> FindLinkAt(const FString& LineText, int32 Column, const FString& BaseDir, TFunctionRef<bool(const FString&)> Exists)
	{
		if (!IsWordChar(LineText, Column))
		{
			return {};
		}

		// The clicked word, bounded by spaces and break characters.
		int32 Left = Column;
		while (IsWordChar(LineText, Left - 1))
		{
			--Left;
		}
		int32 Right = Column;
		while (IsWordChar(LineText, Right + 1))
		{
			++Right;
		}

		// Starts and ends that take in neighbouring words joined by a single space.
		TArray<int32, TInlineAllocator<MaxExtraWords + 1>> Starts = {Left};
		while (Starts.Num() <= MaxExtraWords)
		{
			const int32 Start = Starts.Last();
			if (!(LineText.IsValidIndex(Start - 1) && IsSpace(LineText[Start - 1]) && IsWordChar(LineText, Start - 2)))
			{
				break;
			}
			int32 NewStart = Start - 2;
			while (IsWordChar(LineText, NewStart - 1))
			{
				--NewStart;
			}
			Starts.Add(NewStart);
		}
		TArray<int32, TInlineAllocator<MaxExtraWords + 1>> Ends = {Right};
		while (Ends.Num() <= MaxExtraWords)
		{
			const int32 End = Ends.Last();
			if (!(LineText.IsValidIndex(End + 1) && IsSpace(LineText[End + 1]) && IsWordChar(LineText, End + 2)))
			{
				break;
			}
			int32 NewEnd = End + 2;
			while (IsWordChar(LineText, NewEnd + 1))
			{
				++NewEnd;
			}
			Ends.Add(NewEnd);
		}

		TOptional<FLink> Best;
		int32 BestLength = 0;
		for (const int32 Start : Starts)
		{
			for (const int32 End : Ends)
			{
				const int32 Length = End - Start + 1;
				if (Length <= BestLength)
				{
					continue;
				}
				if (TOptional<FLink> Link = MatchCandidate(LineText.Mid(Start, Length), BaseDir, Exists))
				{
					Best = MoveTemp(Link);
					BestLength = Length;
				}
			}
		}
		return Best;
	}

	void OpenLink(const FLink& Link)
	{
		static const TCHAR* TextExtensions[] = {
		    TEXT("cpp"), TEXT("h"), TEXT("hpp"), TEXT("inl"), TEXT("cs"), TEXT("py"), TEXT("md"), TEXT("ini"),
		    TEXT("json"), TEXT("txt"), TEXT("ps1"), TEXT("bat"), TEXT("cmd"), TEXT("sh"), TEXT("yml"), TEXT("yaml"),
		    TEXT("uproject"), TEXT("uplugin"), TEXT("usf"), TEXT("ush"), TEXT("log"), TEXT("csv")};

		const FString Extension = FPaths::GetExtension(Link.Path);
		bool bIsText = false;
		for (const TCHAR* TextExtension : TextExtensions)
		{
			bIsText |= Extension.Equals(TextExtension, ESearchCase::IgnoreCase);
		}

#if PLATFORM_WINDOWS
		if (bIsText && !FPaths::DirectoryExists(Link.Path))
		{
			FString Target = Link.Path.Replace(TEXT("/"), TEXT("\\"));
			if (Link.Line > 0)
			{
				Target += FString::Printf(TEXT(":%d"), Link.Line);
				if (Link.Column > 0)
				{
					Target += FString::Printf(TEXT(":%d"), Link.Column);
				}
			}
			// "code" is a .cmd on PATH, so it runs through cmd.exe; -g opens the file at line:column.
			const FString Params = FString::Printf(TEXT("/c code -g \"%s\""), *Target);
			FProcHandle Handle = FPlatformProcess::CreateProc(TEXT("cmd.exe"), *Params, true, true, true, nullptr, 0, nullptr, nullptr);
			if (Handle.IsValid())
			{
				FPlatformProcess::CloseProc(Handle);
				return;
			}
		}
#endif
		// Opens a folder, or Explorer with the file selected.
		FPlatformProcess::ExploreFolder(*Link.Path);
	}
} // namespace PGenTerminalLinks
