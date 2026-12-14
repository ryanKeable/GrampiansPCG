#include "Misc/AutomationTest.h"
#include "PGenTerminalLinks.h"

#if WITH_DEV_AUTOMATION_TESTS

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FPGenTerminalLinksTest, "PGen.Terminal.Links", EAutomationTestFlags::EditorContext | EAutomationTestFlags::EngineFilter)

bool FPGenTerminalLinksTest::RunTest(const FString& Parameters)
{
	const FString Base = TEXT("D:/Proj/");
	const TSet<FString> OnDisk = {
	    TEXT("D:/Proj/Source/a.cpp"),
	    TEXT("D:/Proj/Resources/Docs/Kanban"),
	    TEXT("D:/Proj/My Docs/read me.md"),
	    TEXT("D:/Proj/My Docs"),
	    TEXT("D:/Proj/.claude/go-ahead/plan.md"),
	    TEXT("D:/Proj/Resources/Docs/Kanban/m01-2026-11-11.md"),
	    TEXT("D:/Proj/take-2"),
	};
	const auto Exists = [&OnDisk](const FString& Path)
	{ return OnDisk.Contains(Path); };

	struct FCase
	{
		const TCHAR* Text;
		const TCHAR* ClickOn; // the click lands on the first character of this text
		const TCHAR* Path;    // expected path, or nullptr for no link
		int32 Line = 0;
		int32 Column = 0;
	};
	const FCase Cases[] = {
	    {TEXT("  Source/a.cpp:12 has the module"), TEXT("Source"), TEXT("D:/Proj/Source/a.cpp"), 12},
	    {TEXT("Folder: Resources/Docs/Kanban/ is the board"), TEXT("Kanban"), TEXT("D:/Proj/Resources/Docs/Kanban")},
	    {TEXT("See D:\\Proj\\My Docs\\read me.md for notes"), TEXT("Docs"), TEXT("D:/Proj/My Docs/read me.md")},
	    {TEXT("Saved to `.claude/go-ahead/plan.md`, show it"), TEXT(".claude"), TEXT("D:/Proj/.claude/go-ahead/plan.md")},
	    {TEXT("Open https://example.com/a.md now"), TEXT("https"), nullptr},
	    {TEXT("plain words here"), TEXT("words"), nullptr},
	    {TEXT("Edited Source/a.cpp:10:5."), TEXT("a.cpp"), TEXT("D:/Proj/Source/a.cpp"), 10, 5},
	    {TEXT("Read Source/a.cpp:10-20 first"), TEXT("Source"), TEXT("D:/Proj/Source/a.cpp"), 10},
	    {TEXT("(see Source/a.cpp)"), TEXT("Source"), TEXT("D:/Proj/Source/a.cpp")},
	    {TEXT("Card Resources/Docs/Kanban/m01-2026-11-11.md done"), TEXT("m01"), TEXT("D:/Proj/Resources/Docs/Kanban/m01-2026-11-11.md")},
	    {TEXT("\x23BF  Read Source/a.cpp"), TEXT("Source"), TEXT("D:/Proj/Source/a.cpp")},
	    {TEXT("Results in take-2 now"), TEXT("take"), TEXT("D:/Proj/take-2")},
	    {TEXT("plain words here"), TEXT(" here"), nullptr}, // a click on a space
	};

	for (const FCase& Case : Cases)
	{
		const FString Text = Case.Text;
		const int32 Column = Text.Find(Case.ClickOn, ESearchCase::CaseSensitive);
		if (!TestTrue(FString::Printf(TEXT("click text found in '%s'"), Case.Text), Column != INDEX_NONE))
		{
			continue;
		}
		const TOptional<PGenTerminalLinks::FLink> Link = PGenTerminalLinks::FindLinkAt(Text, Column, Base, Exists);
		if (Case.Path == nullptr)
		{
			TestFalse(FString::Printf(TEXT("no link in '%s'"), Case.Text), Link.IsSet());
			continue;
		}
		if (TestTrue(FString::Printf(TEXT("link found in '%s'"), Case.Text), Link.IsSet()))
		{
			TestEqual(FString::Printf(TEXT("path in '%s'"), Case.Text), Link->Path, FString(Case.Path));
			TestEqual(FString::Printf(TEXT("line in '%s'"), Case.Text), Link->Line, Case.Line);
			TestEqual(FString::Printf(TEXT("column in '%s'"), Case.Text), Link->Column, Case.Column);
		}
	}
	return true;
}

#endif // WITH_DEV_AUTOMATION_TESTS
