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
\t\t'options',
\t\t#if ACHIEVEMENTS_ALLOWED 'achievements' #end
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
new_bg = """\t\t// Fondo azul del WebPort con puntos y panel lateral.
\t\tvar bg:FlxSprite = new FlxSprite().makeGraphic(FlxG.width, FlxG.height, 0xFF1647C8);
\t\tbg.scrollFactor.set();
\t\tadd(bg);
\t\tvar rightPanel:FlxSprite = new FlxSprite(690, 0).makeGraphic(590, FlxG.height, 0xFF315FE0);
\t\trightPanel.scrollFactor.set();
\t\tadd(rightPanel);
\t\t// Recursos decorativos originales del menú de Missasinfonia.
\t\tvar cuadros:FlxSprite = new FlxSprite(-4, -60);
\t\tcuadros.frames = Paths.getSparrowAtlas('mainmenu/Cuadros');
\t\tcuadros.animation.addByPrefix('idle', 'CuadrosIdle instancia', 12, true);
\t\tcuadros.animation.play('idle');
\t\tcuadros.setGraphicSize(Std.int(cuadros.width * 0.90));
\t\tcuadros.updateHitbox();
\t\tcuadros.scrollFactor.set();
\t\tadd(cuadros);

\t\t// Album es una imagen de un solo fotograma; cargarla directamente
\t\t// evita depender de la animación del atlas para mostrarla.
\t\tvar album:FlxSprite = new FlxSprite(700, 350);
\t\talbum.loadGraphic(Paths.image('mainmenu/Album'));
\t\talbum.setGraphicSize(Std.int(album.width * 0.43));
\t\talbum.updateHitbox();
\t\talbum.scrollFactor.set();
\t\tadd(album);

\t\tvar disco:FlxSprite = new FlxSprite(900, 365);
\t\tdisco.frames = Paths.getSparrowAtlas('mainmenu/Disco');
\t\tdisco.animation.addByPrefix('idle', 'disco instance', 8, true);
\t\tdisco.animation.play('idle');
\t\tdisco.setGraphicSize(Std.int(disco.width * 0.30));
\t\tdisco.updateHitbox();
\t\tdisco.scrollFactor.set();
\t\tadd(disco);

\t\tvar albumDisco:FlxSprite = new FlxSprite(955, 405);
\t\talbumDisco.frames = Paths.getSparrowAtlas('mainmenu/AlbumDisco');
\t\talbumDisco.animation.addByPrefix('idle', 'disco instance', 8, true);
\t\talbumDisco.animation.play('idle');
\t\talbumDisco.setGraphicSize(Std.int(albumDisco.width * 0.92));
\t\talbumDisco.updateHitbox();
\t\talbumDisco.scrollFactor.set();
\t\tadd(albumDisco);
\t\tfor (i in 0...76)
\t\t{
\t\t\tvar dot:FlxSprite = new FlxSprite((i * 83) % 1280, 28 + ((i * 59) % 650));
\t\t\tdot.makeGraphic(13, 13, 0x557FC7FF);
\t\t\tdot.scrollFactor.set();
\t\t\tadd(dot);
\t\t}
\t\tvar divider:FlxSprite = new FlxSprite(620, -85).makeGraphic(76, 900, FlxColor.WHITE);
\t\tdivider.angle = -9;
\t\tdivider.scrollFactor.set();
\t\tadd(divider);
\t\tvar logoShadow:FlxText = new FlxText(735, 150, 520, "MISSA", 112);
\t\tlogoShadow.setFormat(Paths.font("vcr.ttf"), 112, FlxColor.BLACK, CENTER, FlxTextBorderStyle.OUTLINE, FlxColor.BLACK);
\t\tlogoShadow.angle = -3;
\t\tlogoShadow.scrollFactor.set();
\t\tadd(logoShadow);
\t\tvar logo:FlxText = new FlxText(720, 132, 520, "MISSA", 112);
\t\tlogo.setFormat(Paths.font("vcr.ttf"), 112, 0xFF21E7F2, CENTER, FlxTextBorderStyle.OUTLINE, FlxColor.BLACK);
\t\tlogo.angle = -3;
\t\tlogo.scrollFactor.set();
\t\tadd(logo);
\t\tvar subtitle:FlxText = new FlxText(760, 275, 430, "SIN FONÍA", 52);
\t\tsubtitle.setFormat(Paths.font("vcr.ttf"), 52, FlxColor.WHITE, CENTER, FlxTextBorderStyle.OUTLINE, FlxColor.BLACK);
\t\tsubtitle.angle = -3;
\t\tsubtitle.scrollFactor.set();
\t\tadd(subtitle);
\t\tvar tagline:FlxText = new FlxText(755, 390, 450, "NUEVOS VIDEOS\\nNUEVA MÚSICA\\nNUEVOS RETOS", 30);
\t\ttagline.setFormat(Paths.font("vcr.ttf"), 30, FlxColor.WHITE, CENTER, FlxTextBorderStyle.OUTLINE, FlxColor.BLACK);
\t\ttagline.scrollFactor.set();
\t\tadd(tagline);"""
if old_bg in s:
    s = s.replace(old_bg, new_bg, 1)
elif "Fondo azul del WebPort" not in s:
    raise SystemExit("No se encontró el fondo original.")

old_magenta = """\t\tmagenta = new FlxSprite(-80).loadGraphic(Paths.image('menuDesat'));
\t\tmagenta.antialiasing = ClientPrefs.data.antialiasing;
\t\tmagenta.scrollFactor.set(0, yScroll);
\t\tmagenta.setGraphicSize(Std.int(magenta.width * 1.175));
\t\tmagenta.updateHitbox();
\t\tmagenta.screenCenter();
\t\tmagenta.visible = false;
\t\tmagenta.color = 0xFFfd719b;
\t\tadd(magenta);"""
new_magenta = """\t\tmagenta = new FlxSprite().makeGraphic(FlxG.width, FlxG.height, 0x44FFFFFF);
\t\tmagenta.scrollFactor.set();
\t\tmagenta.visible = false;
\t\tadd(magenta);"""
if old_magenta in s:
    s = s.replace(old_magenta, new_magenta, 1)
elif "magenta = new FlxSprite().makeGraphic" not in s:
    raise SystemExit("No se encontró el overlay de confirmación.")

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
creator = """\tfunction createMenuItem(name:String, x:Float, y:Float):FlxSprite
\t{
\t\tvar menuItem:FlxSprite = new FlxSprite(x, y);
\t\tmenuItem.frames = Paths.getSparrowAtlas('mainmenu/menu_' + name);
\t\tvar idlePrefix:String = (name == 'freeplay' || name == 'options') ? name + ' basic' : name + ' idle';
\t\tvar selectedPrefix:String = (name == 'freeplay' || name == 'options') ? name + ' white' : name + ' selected';
\t\tmenuItem.animation.addByPrefix('idle', idlePrefix, 24, true);
\t\tmenuItem.animation.addByPrefix('selected', selectedPrefix, 24, true);
\t\tmenuItem.animation.play('idle');
\t\tmenuItem.antialiasing = ClientPrefs.data.antialiasing;
\t\tmenuItem.scrollFactor.set();
\t\tvar scale:Float = name == 'achievements' ? 0.52 : 0.88;
\t\tmenuItem.setGraphicSize(Std.int(menuItem.width * scale));
\t\tmenuItem.updateHitbox();
\t\tmenuItems.add(menuItem);
\t\treturn menuItem;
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
\t\tvar selectedItem:FlxSprite;
\t\tswitch(curColumn)
\t\t{
\t\t\tcase CENTER: selectedItem = menuItems.members[curSelected];
\t\t\tcase LEFT: selectedItem = leftItem;
\t\t\tcase RIGHT: selectedItem = rightItem;
\t\t}
\t\tif (selectedItem != null)
\t\t\tcamFollow.y = selectedItem.getGraphicMidpoint().y;
\t}
"""

s = s[:start] + change + s[end:]

p.write_text(s, encoding="utf-8")
print("MainMenuState actualizado: fondo, separación, marca y cinco opciones.")
