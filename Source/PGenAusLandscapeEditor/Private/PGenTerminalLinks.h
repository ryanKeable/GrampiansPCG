#pragma once

#include "CoreMinimal.h"

/** Finds a file path in a line of terminal text, the way Windows Terminal and VS Code do for Ctrl+click. */
namespace PGenTerminalLinks
{
	struct FLink
	{
		/** Full path with forward slashes, without any :line suffix. */
		FString Path;
		/** 1-based line read from a :line suffix, or 0 when there is none. */
		int32 Line = 0;
		/** 1-based column read from a :line:column suffix, or 0 when there is none. */
		int32 Column = 0;
	};

	/**
	 * Returns the existing file or folder named by the text around Column in LineText.
	 * Relative paths are resolved from BaseDir. A path with spaces is found by growing the span
	 * one word at a time while it still names something that exists; the longest match wins.
	 */
	TOptional<FLink> FindLinkAt(const FString& LineText, int32 Column, const FString& BaseDir, TFunctionRef<bool(const FString&)> Exists);

	/** Opens the link: text and source files in VS Code at the line, everything else in Explorer. */
	void OpenLink(const FLink& Link);
} // namespace PGenTerminalLinks
