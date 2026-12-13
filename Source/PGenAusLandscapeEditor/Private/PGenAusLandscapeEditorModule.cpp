#include "Framework/Application/SlateApplication.h"
#include "Framework/Docking/TabManager.h"
#include "Modules/ModuleManager.h"
#include "SPGenTerminal.h"
#include "Widgets/Docking/SDockTab.h"
#include "Widgets/Layout/SScrollBar.h"
#include "Widgets/SBoxPanel.h"
#include "WorkspaceMenuStructure.h"
#include "WorkspaceMenuStructureModule.h"

#define LOCTEXT_NAMESPACE "PGenAusLandscapeEditor"

namespace
{
	const FName PGenTerminalTabName("PGenTerminal");

	/** Same layout as Epic's Terminal tab, with SPGenTerminal in place of STerminal. */
	TSharedRef<SDockTab> SpawnPGenTerminalTab(const FSpawnTabArgs& SpawnTabArgs)
	{
		TSharedRef<SScrollBar> Scrollbar = SNew(SScrollBar)
		                                       .Orientation(Orient_Vertical)
		                                       .AlwaysShowScrollbar(true)
		                                       .Thickness(FVector2D(6.0f, 6.0f));

		TSharedRef<SPGenTerminal> Terminal = SNew(SPGenTerminal).ExternalScrollbar(Scrollbar);

		TSharedRef<SDockTab> DockTab = SNew(SDockTab)
		                                   .TabRole(ETabRole::NomadTab)
		                                       [SNew(SHorizontalBox) + SHorizontalBox::Slot().FillWidth(1.0f)[Terminal] + SHorizontalBox::Slot().AutoWidth()[Scrollbar]];

		// Focus the terminal when the tab header is clicked, as Epic's tab does (only on a user click, to avoid a focus loop).
		TWeakPtr<SPGenTerminal> WeakTerminal = Terminal;
		DockTab->SetOnTabActivated(SDockTab::FOnTabActivatedCallback::CreateLambda(
		    [WeakTerminal](TSharedRef<SDockTab>, ETabActivationCause ActivationCause)
		    {
			    if (ActivationCause != ETabActivationCause::UserClickedOnTab)
			    {
				    return;
			    }
			    if (TSharedPtr<SPGenTerminal> Pinned = WeakTerminal.Pin())
			    {
				    FSlateApplication::Get().SetKeyboardFocus(Pinned);
			    }
		    }));

		return DockTab;
	}
} // namespace

class FPGenAusLandscapeEditorModule : public IModuleInterface
{
public:
	virtual void StartupModule() override
	{
		FGlobalTabmanager::Get()
		    ->RegisterNomadTabSpawner(PGenTerminalTabName, FOnSpawnTab::CreateStatic(&SpawnPGenTerminalTab))
		    .SetDisplayName(LOCTEXT("PGenTerminal", "Terminal (PGen)"))
		    .SetTooltipText(LOCTEXT("PGenTerminalTooltip", "Terminal with Ctrl+click to open printed paths and Shift+Enter for a new line."))
		    .SetGroup(WorkspaceMenu::GetMenuStructure().GetToolsCategory())
		    // A new tab on every open, as Epic's Terminal does.
		    .SetReuseTabMethod(FOnFindTabToReuse::CreateLambda([](const FTabId&)
			                                                   { return TSharedPtr<SDockTab>(); }));
	}

	virtual void ShutdownModule() override
	{
		if (FSlateApplication::IsInitialized())
		{
			FGlobalTabmanager::Get()->UnregisterNomadTabSpawner(PGenTerminalTabName);
		}
	}
};

IMPLEMENT_MODULE(FPGenAusLandscapeEditorModule, PGenAusLandscapeEditor)

#undef LOCTEXT_NAMESPACE
