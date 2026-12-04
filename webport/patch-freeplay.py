from pathlib import Path

p = Path("source/states/FreeplayState.hx")
s = p.read_text(encoding="utf-8")

# Custom arcade artwork is layered over the existing song/highscore logic.
if "var missaArcadeBackground:FlxSprite;" not in s:
    anchor = "\tvar bg:FlxSprite;"
    if anchor not in s:
        raise SystemExit("No se encontró la declaración del fondo en FreeplayState.")
    s = s.replace(anchor, anchor + """
	var missaArcadeBackground:FlxSprite;
	var missaArcadeMachine:FlxSprite;
	var missaArcadeScreen:FlxSprite;
	var missaSongTitle:FlxSprite;
	var missaSongFallback:FlxText;
	var missaArcadeMode:Bool = true;
""", 1)

# Add the arcade layer immediately after the stock background.
anchor = """		bg = new FlxSprite().loadGraphic(Paths.image('menuDesat'));
		bg.antialiasing = ClientPrefs.data.antialiasing;
		add(bg);
		bg.screenCenter();"""
replacement = anchor + """

		// Freeplay personalizado de VS Missasinfonia: fondo, arcade y pantalla.
		setupMissaArcadeFreeplay();"""
if "setupMissaArcadeFreeplay();" not in s:
    if anchor not in s:
        raise SystemExit("No se encontró la creación del fondo original de Freeplay.")
    s = s.replace(anchor, replacement, 1)

# Do not show the generic song list: the artwork/title is the selector's visual identity.
anchor = "\tpublic function updateTexts(elapsed:Float = 0.0)\n\t{"
if anchor in s and "if (missaArcadeMode) return;" not in s:
    s = s.replace(anchor, anchor + "\n\t\tif (missaArcadeMode) return;", 1)

# Keep the selected song's difficulty as a label only (no arrow affordance).
old_diff = """		if (Difficulty.list.length > 1)
			diffText.text = '< ' + displayDiff.toUpperCase() + ' >';
		else
			diffText.text = displayDiff.toUpperCase();"""
new_diff = """		diffText.text = displayDiff.toUpperCase();"""
if old_diff in s:
    s = s.replace(old_diff, new_diff, 1)
elif "diffText.text = displayDiff.toUpperCase();" not in s:
    raise SystemExit("No se encontró el texto de dificultad del Freeplay.")

# The Android screenshot's arrow/letter touch controls are intentionally not ported.
s = s.replace("""			if (controls.UI_LEFT_P)
			{
				changeDiff(-1);
				_updateSongLastDifficulty();
			}
			else if (controls.UI_RIGHT_P)
			{
				changeDiff(1);
				_updateSongLastDifficulty();
			}
""", "", 1)

# Update arcade screen and song-title graphic whenever the selected song changes.
anchor = """		Mods.currentModDirectory = songs[curSelected].folder;
		PlayState.storyWeek = songs[curSelected].week;"""
if anchor in s and "updateMissaArcadeArtwork();" not in s:
    s = s.replace(anchor, """		updateMissaArcadeArtwork();
""" + anchor, 1)

# Insert helpers before changeSelection().
anchor = "\tfunction changeSelection(change:Int = 0, playSound:Bool = true)"
helpers = r'''
	function setupMissaArcadeFreeplay():Void
	{
		// El fondo original del motor queda oculto detrás del diseño del mod.
		bg.visible = false;

		missaArcadeBackground = new FlxSprite();
		missaArcadeBackground.frames = Paths.getSparrowAtlas('freeplay/Cuadros');
		missaArcadeBackground.animation.addByPrefix('idle', 'Cuadros', 12, true);
		missaArcadeBackground.animation.play('idle');
		missaArcadeBackground.setGraphicSize(FlxG.width, FlxG.height);
		missaArcadeBackground.updateHitbox();
		missaArcadeBackground.scrollFactor.set();
		add(missaArcadeBackground);

		missaArcadeMachine = new FlxSprite();
		missaArcadeMachine.frames = Paths.getSparrowAtlas('freeplay/Maquinita');
		missaArcadeMachine.animation.addByPrefix('idle', 'Maquinita', 12, true);
		missaArcadeMachine.animation.play('idle');
		var machineScale:Float = Math.min((FlxG.width * 0.57) / missaArcadeMachine.width, (FlxG.height * 0.96) / missaArcadeMachine.height);
		missaArcadeMachine.setGraphicSize(Std.int(missaArcadeMachine.width * machineScale));
		missaArcadeMachine.updateHitbox();
		missaArcadeMachine.x = FlxG.width * 0.055;
		missaArcadeMachine.y = (FlxG.height - missaArcadeMachine.height) * 0.5;
		missaArcadeMachine.scrollFactor.set();
		add(missaArcadeMachine);

		missaArcadeScreen = new FlxSprite();
		missaArcadeScreen.scrollFactor.set();
		add(missaArcadeScreen);

		missaSongTitle = new FlxSprite();
		missaSongTitle.scrollFactor.set();
		add(missaSongTitle);

		missaSongFallback = new FlxText(FlxG.width * 0.60, FlxG.height * 0.39, FlxG.width * 0.36, '', 44);
		missaSongFallback.setFormat(Paths.font("vcr.ttf"), 44, FlxColor.WHITE, CENTER, FlxTextBorderStyle.OUTLINE, FlxColor.BLACK);
		missaSongFallback.scrollFactor.set();
		missaSongFallback.visible = false;
		add(missaSongFallback);
	}

	function normalizeMissaSongName(value:String):String
	{
		var result = value.toLowerCase();
		result = StringTools.replace(result, " ", "");
		result = StringTools.replace(result, "-", "");
		result = StringTools.replace(result, "_", "");
		result = StringTools.replace(result, "'", "");
		result = StringTools.replace(result, "!", "");
		result = StringTools.replace(result, "?", "");
		return result;
	}

	function updateMissaArcadeArtwork():Void
	{
		if (songs == null || songs.length == 0 || missaArcadeScreen == null) return;

		var key = normalizeMissaSongName(songs[curSelected].songName);
		var screenFile:String = null;
		var titleFile:String = null;

		switch (key)
		{
			case "billy": screenFile = "Billy"; titleFile = "Billy";
			case "goodfun": screenFile = "Goodfun"; titleFile = "Goodfun";
			case "lyrics": screenFile = "Lyrics"; titleFile = "Lyrics";
			case "ovs": screenFile = "OvS"; titleFile = "OvS";
			case "pizza": screenFile = "Pizza"; titleFile = "Pizza";
			case "wizard": screenFile = "Wizard"; titleFile = "Wizard";
			case "aquiestoy": screenFile = "aqui-estoy"; titleFile = "Aqui-estoy";
			case "ignt": screenFile = "ignt"; titleFile = "IGNT";
			case "kirby": screenFile = "kirby"; titleFile = "rap_kirby";
			case "pokemon", "pokemongo": screenFile = "pokeball"; titleFile = "Pokemon_go";
			case "cancionmar": titleFile = "Cancionmar";
			case "determinacion": titleFile = "Determinacion";
			case "grapesoda": titleFile = "Grape-soda";
			case "nightmare": titleFile = "Nightmare";
			case "rapmario", "rapmario3": titleFile = "Rapmario3";
			case "beepystyle": titleFile = "beepy-style";
			case "firulais": titleFile = "firulais";
			case "rocktime": titleFile = "rocktime";
		}

		missaArcadeScreen.visible = false;
		if (screenFile != null)
		{
			missaArcadeScreen.loadGraphic(Paths.image('freeplay/Screen/' + screenFile));
			missaArcadeScreen.setGraphicSize(Std.int(FlxG.width * 0.285), Std.int(FlxG.height * 0.235));
			missaArcadeScreen.updateHitbox();
			missaArcadeScreen.x = FlxG.width * 0.225;
			missaArcadeScreen.y = FlxG.height * 0.365;
			missaArcadeScreen.visible = true;
		}

		missaSongTitle.visible = false;
		missaSongFallback.visible = false;
		if (titleFile != null)
		{
			missaSongTitle.loadGraphic(Paths.image('freeplay/freeplayText/' + titleFile));
			var titleScale:Float = Math.min((FlxG.width * 0.39) / missaSongTitle.width, (FlxG.height * 0.48) / missaSongTitle.height);
			missaSongTitle.setGraphicSize(Std.int(missaSongTitle.width * titleScale));
			missaSongTitle.updateHitbox();
			missaSongTitle.x = FlxG.width * 0.60 + (FlxG.width * 0.37 - missaSongTitle.width) * 0.5;
			missaSongTitle.y = FlxG.height * 0.34 + (FlxG.height * 0.50 - missaSongTitle.height) * 0.5;
			missaSongTitle.visible = true;
		}
		else
		{
			missaSongFallback.text = songs[curSelected].songName.toUpperCase();
			missaSongFallback.visible = true;
		}
	}

'''
if anchor in s and "function setupMissaArcadeFreeplay()" not in s:
    s = s.replace(anchor, helpers + anchor, 1)
elif "function setupMissaArcadeFreeplay()" not in s:
    raise SystemExit("No se encontró changeSelection para insertar las funciones del arcade.")

# Add checks to prevent a silent partial patch.
for token in ["freeplay/Cuadros", "freeplay/Maquinita", "freeplay/Screen/", "freeplay/freeplayText/", "updateMissaArcadeArtwork();"]:
    if token not in s:
        raise SystemExit("Falta la integración visual requerida: " + token)

p.write_text(s, encoding="utf-8")
print("Freeplay arcade personalizado integrado en FreeplayState.")
