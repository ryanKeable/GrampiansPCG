#include "SPGenTerminal.h"

#include "Misc/Paths.h"
#include "PGenTerminalLinks.h"

/**
 * STerminal keeps its screen buffer and cell metrics private. Explicit template instantiation may name
 * private members (C++ [temp.explicit]), which gives read access without changing the engine. If an
 * engine update renames one of these fields, this file stops compiling; it cannot fail silently.
 */
namespace PGenTerminalPrivate
{
	template <typename TagType, typename TagType::FType Member>
	struct TPrivateMember
	{
		friend typename TagType::FType GetPrivate(TagType) { return Member; }
	};

	struct FBufferTag
	{
		using FType = FTerminalBuffer STerminal::*;
		friend FType GetPrivate(FBufferTag);
	};
	struct FCellWidthTag
	{
		using FType = float STerminal::*;
		friend FType GetPrivate(FCellWidthTag);
	};
	struct FCellHeightTag
	{
		using FType = float STerminal::*;
		friend FType GetPrivate(FCellHeightTag);
	};
	struct FViewportRowsTag
	{
		using FType = int32 STerminal::*;
		friend FType GetPrivate(FViewportRowsTag);
	};
	struct FScrollOffsetTag
	{
		using FType = int32 STerminal::*;
		friend FType GetPrivate(FScrollOffsetTag);
	};

	template struct TPrivateMember<FBufferTag, &STerminal::Buffer>;
	template struct TPrivateMember<FCellWidthTag, &STerminal::CellWidth>;
	template struct TPrivateMember<FCellHeightTag, &STerminal::CellHeight>;
	template struct TPrivateMember<FViewportRowsTag, &STerminal::ViewportRows>;
	template struct TPrivateMember<FScrollOffsetTag, &STerminal::ScrollOffset>;
} // namespace PGenTerminalPrivate

void SPGenTerminal::Construct(const FArguments& InArgs)
{
	STerminal::Construct(STerminal::FArguments().ExternalScrollbar(InArgs._ExternalScrollbar));
}

FReply SPGenTerminal::OnKeyDown(const FGeometry& MyGeometry, const FKeyEvent& InKeyEvent)
{
	if (InKeyEvent.GetKey() == EKeys::Enter && InKeyEvent.IsShiftDown() && !InKeyEvent.IsControlDown() && !InKeyEvent.IsAltDown())
	{
		// ExecuteCommand appends a carriage return, so this writes ESC + CR (Meta+Enter), which Claude Code reads as a new line.
		ExecuteCommand(TEXT("\x1b"));
		return FReply::Handled();
	}
	return STerminal::OnKeyDown(MyGeometry, InKeyEvent);
}

FReply SPGenTerminal::OnMouseButtonDown(const FGeometry& MyGeometry, const FPointerEvent& MouseEvent)
{
	if (MouseEvent.GetEffectingButton() == EKeys::LeftMouseButton && MouseEvent.IsControlDown())
	{
		FString RowText;
		int32 Column = 0;
		if (GetRowUnderMouse(MyGeometry, MouseEvent, RowText, Column))
		{
			const FString BaseDir = FPaths::ConvertRelativePathToFull(FPaths::ProjectDir());
			const auto Exists = [](const FString& Path)
			{ return FPaths::FileExists(Path) || FPaths::DirectoryExists(Path); };
			if (TOptional<PGenTerminalLinks::FLink> Link = PGenTerminalLinks::FindLinkAt(RowText, Column, BaseDir, Exists))
			{
				PGenTerminalLinks::OpenLink(*Link);
				return FReply::Handled();
			}
		}
	}
	return STerminal::OnMouseButtonDown(MyGeometry, MouseEvent);
}

bool SPGenTerminal::GetRowUnderMouse(const FGeometry& MyGeometry, const FPointerEvent& MouseEvent, FString& OutRowText, int32& OutColumn) const
{
	using namespace PGenTerminalPrivate;
	const FTerminalBuffer& TerminalBuffer = this->*GetPrivate(FBufferTag());
	const float Width = this->*GetPrivate(FCellWidthTag());
	const float Height = this->*GetPrivate(FCellHeightTag());
	const int32 Rows = this->*GetPrivate(FViewportRowsTag());
	const int32 Scroll = this->*GetPrivate(FScrollOffsetTag());

	const int32 Columns = TerminalBuffer.GetColumns();
	if (Columns <= 0 || Rows <= 0 || Width <= 0.0f || Height <= 0.0f)
	{
		return false;
	}

	// Same mapping as STerminal::PixelToCell.
	const FVector2D Local = MyGeometry.AbsoluteToLocal(MouseEvent.GetScreenSpacePosition());
	OutColumn = FMath::Clamp(FMath::FloorToInt32(static_cast<float>(Local.X) / Width), 0, Columns - 1);
	const int32 ViewportRow = FMath::Clamp(FMath::FloorToInt32(static_cast<float>(Local.Y) / Height), 0, Rows - 1);
	const int32 AbsoluteRow = TerminalBuffer.GetAbsoluteRow(ViewportRow, Scroll);

	OutRowText.Reset(Columns);
	for (int32 Index = 0; Index < Columns; ++Index)
	{
		const TCHAR Character = TerminalBuffer.GetCell(AbsoluteRow, Index).Character;
		OutRowText.AppendChar(Character == TEXT('\0') ? TEXT(' ') : Character);
	}
	return true;
}
