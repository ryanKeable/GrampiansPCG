#pragma once

#include "CoreMinimal.h"
#include "STerminal.h"

/**
 * Epic's terminal with the project's utilities:
 * Ctrl+click opens a printed file or folder, Shift+Enter starts a new line in Claude Code.
 */
class SPGenTerminal : public STerminal
{
public:
	SLATE_BEGIN_ARGS(SPGenTerminal)
	{
	}
	SLATE_ARGUMENT(TSharedPtr<SScrollBar>, ExternalScrollbar)
	SLATE_END_ARGS()

	void Construct(const FArguments& InArgs);

	//~ Begin SWidget interface
	virtual FReply OnKeyDown(const FGeometry& MyGeometry, const FKeyEvent& InKeyEvent) override;
	virtual FReply OnMouseButtonDown(const FGeometry& MyGeometry, const FPointerEvent& MouseEvent) override;
	//~ End SWidget interface

private:
	/** The text of the row under the mouse, one character per cell, and the clicked column. */
	bool GetRowUnderMouse(const FGeometry& MyGeometry, const FPointerEvent& MouseEvent, FString& OutRowText, int32& OutColumn) const;
};
