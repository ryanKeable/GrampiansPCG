// Copyright Epic Games, Inc. All Rights Reserved.

using UnrealBuildTool;
using System.Collections.Generic;

public class PGenAusLandscapeEditorTarget : TargetRules
{
	public PGenAusLandscapeEditorTarget( TargetInfo Target) : base(Target)
	{
		Type = TargetType.Editor;
		DefaultBuildSettings = BuildSettingsVersion.V7;
		IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
		ExtraModuleNames.Add("PGenAusLandscape");
		ExtraModuleNames.Add("PGenAusLandscapeEditor");
	}
}
