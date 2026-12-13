using UnrealBuildTool;

public class PGenAusLandscapeEditor : ModuleRules
{
	public PGenAusLandscapeEditor(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PrivateDependencyModuleNames.AddRange(new string[] {
			"Core",
			"CoreUObject",
			"Engine",
			"InputCore",
			"Slate",
			"SlateCore",
			"Terminal",
			"WorkspaceMenuStructure",
		});
	}
}
