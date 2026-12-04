from pathlib import Path

p = Path("source/states/MainMenuState.hx")
s = p.read_text(encoding="utf-8")

old_options = """\tvar optionShit:Array<String> = [
\t\t'story_mode',
\t\t'freeplay',
\t\t#if MODS_ALLOWED 'mods', #end
\t\t'credits'
\t];"""
new_options = """\tvar optionShit:Array<String> = [
\t\t'story_mode',
\t\t'freeplay',
\t\t'credits',
\t\t'donate',
\t\t'options'
\t];"""
if old_options in s:
    s = s.replace(old_options, new_options, 1)
elif new_options not in s:
    raise SystemExit("No se encontró el arreglo original de opciones del Main Menu.")

old_columns = "var leftOption:String = #if ACHIEVEMENTS_ALLOWED 'achievements' #else null #end;\n\tvar rightOption:String = 'options';"
new_columns = "var leftOption:String = null;\n\tvar rightOption:String = null;"
if old_columns in s:
    s = s.replace(old_columns, new_columns, 1)

old_bg = """\t\tvar yScroll:Float = 0.25;
\t\tvar bg:FlxSprite = new FlxSprite(-80).loadGraphic(Paths.image('menuBG'));
\t\tbg.antialiasing = ClientPrefs.data.antialiasing;
\t\tbg.scrollFactor.set(0, yScroll);
\t\tbg.setGraphicSize(Std.int(bg.width * 1.175));
\t\tbg.updateHitbox();
\t\tbg.screenCenter();
\t\tadd(bg);"""
new_bg = """\t\t// Fondo sólido personalizado detrás de los elementos del menú.
\t\tvar bg:FlxSprite = new FlxSprite().makeGraphic(FlxG.width, FlxG.height, 0xFF515AEE);
\t\tbg.scrollFactor.set(0, 0);
\t\tadd(bg);

\t\t// Se conserva Cuadros sobre el fondo predeterminado.
\t\tvar cuadros:FlxSprite = new FlxSprite(-4, -60);
\t\tcuadros.frames = Paths.getSparrowAtlas('mainmenu/Cuadros');
\t\tcuadros.animation.addByPrefix('idle', 'CuadrosIdle instancia', 12, true);
\t\tcuadros.animation.play('idle');
\t\tcuadros.setGraphicSize(Std.int(cuadros.width * 0.90));
\t\tcuadros.updateHitbox();
\t\tcuadros.scrollFactor.set(0, 0);
\t\tadd(cuadros);

		// Album se muestra solamente cuando Freeplay está seleccionado.
		albumPreview = new FlxSprite();
		albumPreview.frames = Paths.getSparrowAtlas('mainmenu/Album');
		albumPreview.animation.addByPrefix('idle', 'cosa', 24, false);
		albumPreview.animation.play('idle');
		var albumScale:Float = Math.min((FlxG.width * 0.43) / albumPreview.width, (FlxG.height * 0.80) / albumPreview.height);
		albumPreview.setGraphicSize(Std.int(albumPreview.width * albumScale));
		albumPreview.updateHitbox();
		albumPreview.x = FlxG.width - albumPreview.width - 44;
		albumPreview.y = (FlxG.height - albumPreview.height) * 0.5;
		albumPreview.scrollFactor.set(0, 0);
		albumPreview.visible = false;
		add(albumPreview);

\t\t// El disco decorativo se conserva; se elimina únicamente Album.
\t\tvar disco:FlxSprite = new FlxSprite(900, 365);
\t\tdisco.frames = Paths.getSparrowAtlas('mainmenu/Disco');
\t\tdisco.animation.addByPrefix('idle', 'disco instance', 8, true);
\t\tdisco.animation.play('idle');
\t\tdisco.setGraphicSize(Std.int(disco.width * 0.30));
\t\tdisco.updateHitbox();
\t\tdisco.scrollFactor.set(0, 0);
\t\tadd(disco);

\t\tvar albumDisco:FlxSprite = new FlxSprite(955, 405);
\t\talbumDisco.frames = Paths.getSparrowAtlas('mainmenu/AlbumDisco');
\t\talbumDisco.animation.addByPrefix('idle', 'disco instance', 8, true);
\t\talbumDisco.animation.play('idle');
\t\talbumDisco.setGraphicSize(Std.int(albumDisco.width * 0.92));
\t\talbumDisco.updateHitbox();
\t\talbumDisco.scrollFactor.set(0, 0);
\t\tadd(albumDisco);"""
if old_bg in s:
    s = s.replace(old_bg, new_bg, 1)
elif "Fondo azul del WebPort" not in s:
    raise SystemExit("No se encontró el fondo original.")

# El overlay magenta pertenece al motor base y puede variar entre revisiones.
# No exigir una ruta/asset concreto: solo evitar la referencia fuera de alcance a yScroll.
s = s.replace("magenta.scrollFactor.set(0, yScroll);", "magenta.scrollFactor.set(0, 0.25);")

# La lista ocupa cinco botones dentro de la pantalla: la cámara permanece centrada
# para que no desplace los elementos al cambiar de opción.
old_follow = "camFollow = new FlxObject(0, 0, 1, 1);"
new_follow = "camFollow = new FlxObject(FlxG.width / 2, FlxG.height / 2, 1, 1);"
if old_follow in s:
    s = s.replace(old_follow, new_follow, 1)
elif new_follow not in s:
    raise SystemExit("No se encontró la posición inicial de camFollow.")

old_loop = """\t\tfor (num => option in optionShit)
\t\t{
\t\t\tvar item:FlxSprite = createMenuItem(option, 0, (num * 140) + 90);
\t\t\titem.y += (4 - optionShit.length) * 70; // Offsets for when you have anything other than 4 items
\t\t\titem.screenCenter(X);
\t\t}"""
new_loop = """\t\tfor (num => option in optionShit)
\t\t{
\t\t\tvar item:FlxSprite = createMenuItem(option, 48, 78 + (num * 112));
\t\t\titem.x = 48;
\t\t}"""
if old_loop in s:
    s = s.replace(old_loop, new_loop, 1)
elif "78 + (num * 112)" not in s:
    raise SystemExit("No se encontró el bucle de opciones.")

start = s.index("\tfunction createMenuItem(")
end = s.index("\n\tvar selectedSomethin:Bool", start)
creator = """\tvar previewLogo:FlxSprite;\n	var albumPreview:FlxSprite;\n\tfunction createMenuItem(name:String, x:Float, y:Float):FlxSprite
\t{
\t\tvar menuItem:FlxSprite = new FlxSprite(x, y);
\t\tmenuItem.frames = Paths.getSparrowAtlas('mainmenu/menu_' + name);
\t\tvar idlePrefix:String = name + ' basic';
\t\tvar selectedPrefix:String = name + ' white';
\t\tmenuItem.animation.addByPrefix('idle', idlePrefix, 24, true);
\t\tmenuItem.animation.addByPrefix('selected', selectedPrefix, 24, true);
\t\tmenuItem.animation.play('idle');
\t\tmenuItem.antialiasing = ClientPrefs.data.antialiasing;
\t\tmenuItem.scrollFactor.set();
\t\tvar scale:Float = 0.88;
\t\tmenuItem.setGraphicSize(Std.int(menuItem.width * scale));
\t\tmenuItem.updateHitbox();
\t\tmenuItems.add(menuItem);
\t\treturn menuItem;
\t}

\tfunction updateLogoPreview(name:String):Void
\t{
\t\tif (albumPreview != null)
			albumPreview.visible = (name == 'freeplay');

		if (previewLogo != null)
\t\t{
\t\t\tremove(previewLogo, true);
\t\t\tpreviewLogo.destroy();
\t\t\tpreviewLogo = null;
\t\t}

\t\tvar image:String = null;
\t\tvar prefix:String = null;
\t\tswitch (name)
\t\t{
\t\t\tcase 'story_mode':
\t\t\t\timage = 'LogoStoryMode';
\t\t\t\tprefix = 'LogoStoryMode';
\t\t\tcase 'credits':
\t\t\t\timage = 'LogoCredits';
\t\t\t\tprefix = 'CreditsLogo';
\t\t\tcase 'donate':
\t\t\t\timage = 'LogoYoutube';
\t\t\t\tprefix = 'LogoYoutube';
\t\t\tcase 'options':
\t\t\t\timage = 'LogoOpciones';
\t\t\t\tprefix = 'LogoOptions';
\t\t}

\t\t// Todavía no hay un logo exclusivo para Freeplay; dejamos libre esa zona.
\t\tif (image == null || prefix == null) return;

\t\tpreviewLogo = new FlxSprite();
\t\tpreviewLogo.frames = Paths.getSparrowAtlas(image);
\t\tpreviewLogo.animation.addByPrefix('idle', prefix, 24, true);
\t\tpreviewLogo.animation.play('idle', true);
\t\tpreviewLogo.antialiasing = ClientPrefs.data.antialiasing;
\t\tpreviewLogo.scrollFactor.set(0, 0);

\t\tvar maxWidth:Float = FlxG.width * 0.42;
\t\tvar maxHeight:Float = FlxG.height * 0.82;
\t\tvar fitScale:Float = Math.min(maxWidth / previewLogo.width, maxHeight / previewLogo.height);
\t\tpreviewLogo.setGraphicSize(Std.int(previewLogo.width * fitScale));
\t\tpreviewLogo.updateHitbox();
\t\tpreviewLogo.x = FlxG.width - previewLogo.width - (FlxG.width * 0.035);
\t\tpreviewLogo.y = (FlxG.height - previewLogo.height) * 0.5;
\t\tadd(previewLogo);
\t}
"""

s = s[:start] + creator + s[end:]

start = s.index("\tfunction changeItem(")
end = s.rindex("\n}")
change = """\tfunction changeItem(change:Int = 0)
\t{
\t\tif(change != 0) curColumn = CENTER;
\t\tcurSelected = FlxMath.wrap(curSelected + change, 0, optionShit.length - 1);
\t\tFlxG.sound.play(Paths.sound('scrollMenu'));
\t\tfor (i in 0...menuItems.members.length)
\t\t{
\t\t\tvar item = menuItems.members[i];
\t\t\tvar selected = (i == curSelected && curColumn == CENTER);
\t\t\titem.animation.play(selected ? 'selected' : 'idle');
\t\t\titem.centerOffsets();
\t\t\titem.alpha = selected ? 1.0 : 0.78;
\t\t}
\t\tupdateLogoPreview(optionShit[curSelected]);
\t}
"""

s = s[:start] + change + s[end:]


# Donate está dentro de optionShit, para compartir navegación y confirmación.
old_donate_url = "CoolUtil.browserLoad('https://ninja-muffin24.itch.io/funkin');"
new_donate_url = "CoolUtil.browserLoad('https://www.youtube.com/@MissaSinfonia');"
if old_donate_url in s:
    s = s.replace(old_donate_url, new_donate_url, 1)
elif new_donate_url not in s:
    raise SystemExit("No se encontró el destino Donate original.")

# Mantener el menú en una composición fija: los cinco botones y decoraciones
# permanecen visibles sin que la cámara desplace el fondo al cambiar selección.
s = s.replace("magenta.scrollFactor.set(0, 0.25);", "magenta.scrollFactor.set(0, 0);")

required = [
    "'story_mode'", "'freeplay'", "'credits'", "'donate'", "'options'",
    "name + ' basic'", "name + ' white'",
    "https://www.youtube.com/@MissaSinfonia",
    "mainmenu/Cuadros", "mainmenu/Album", "mainmenu/Disco", "mainmenu/AlbumDisco"
]
for token in required:
    if token not in s:
        raise SystemExit("Falta una pieza del Main Menu: " + token)
if "donateButton" in s:
    raise SystemExit("El botón Donate separado no debe existir.")

p.write_text(s, encoding="utf-8")
print("Main Menu preparado con cinco opciones en navegación única.")


# Integrar los créditos del mod en CreditsState usando el archivo estándar data/credits.txt.
credits_path = Path("source/states/CreditsState.hx")
credits_source = credits_path.read_text(encoding="utf-8")
credits_old = """for(i in defaultList)
			creditsStuff.push(i);"""
credits_new = """// Créditos propios de VS Missasinfonia V3, cargados desde data/credits.txt.
		// Formato: nombre::icono::descripción::enlace::color.
		var modCreditsText:String = Paths.getTextFromFile('data/credits.txt');
		if (modCreditsText != null && modCreditsText.length > 0)
		{
			var modCreditRows:Array<Array<String>> = [];
			modCreditsText = StringTools.replace(modCreditsText, "\\r", "");
			modCreditsText = StringTools.replace(modCreditsText, "\\uFEFF", "");
			for (line in modCreditsText.split("\\n"))
			{
				var arr:Array<String> = line.replace('\\\\n', '\\n').split("::");
				if (arr.length >= 5 && arr[0].trim().length > 0)
					modCreditRows.push(arr);
			}
			if (modCreditRows.length > 0)
			{
				creditsStuff.push(["VS Missasinfonia V3"]);
				for (credit in modCreditRows) creditsStuff.push(credit);
				creditsStuff.push([""]);
			}
		}

		for(i in defaultList)
			creditsStuff.push(i);"""
if credits_old in credits_source:
    credits_source = credits_source.replace(credits_old, credits_new, 1)
elif credits_new not in credits_source:
    raise SystemExit("No se encontró el punto de inserción de créditos en CreditsState.hx.")
credits_path.write_text(credits_source, encoding="utf-8")
print("CreditsState preparado para mostrar los créditos del mod.")
