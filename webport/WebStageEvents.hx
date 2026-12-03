package backend;

import states.PlayState;

/**
 * HTML5 replacement for the background-only parts of the mod's Lua stage
 * scripts. Stage sprites are created from StageData JSON and looked up by
 * their original Lua object names.
 */
class WebStageEvents
{
    public static function onStepHit(state:PlayState, step:Int):Void
    {
        if (state == null) return;

        var stage:String = PlayState.curStage;
        var song:String = state.songName;

        // MissalaGG: the original Goodfun/Grape_soda Lua scripts switch
        // between the normal room and its neon duplicate at these exact steps.
        if (stage == "MissalaGG")
        {
            var isGoodfun:Bool = song == "goodfun";
            var isGrape:Bool = song == "grape_soda" || song == "grape-soda";
            var turnNeonOn:Bool = (isGoodfun && (step == 512 || step == 1552))
                || (isGrape && (step == 568 || step == 1704));
            var turnNeonOff:Bool = (isGoodfun && (step == 896 || step == 2048))
                || (isGrape && (step == 824 || step == 2472));

            if (turnNeonOn)
            {
                setAlpha(state, "fondo", 0);
                setAlpha(state, "alf", 0);
                setAlpha(state, "tableta", 0);
                setAlpha(state, "tele", 0);
                setAlpha(state, "fondo2", 1);
                setAlpha(state, "alf2", 1);
                setAlpha(state, "tableta2", 1);
                setAlpha(state, "tele2", 1);
            }
            else if (turnNeonOff)
            {
                setAlpha(state, "fondo", 1);
                setAlpha(state, "alf", 1);
                setAlpha(state, "tableta", 1);
                setAlpha(state, "tele", 1);
                setAlpha(state, "fondo2", 0);
                setAlpha(state, "alf2", 0);
                setAlpha(state, "tableta2", 0);
                setAlpha(state, "tele2", 0);
            }
            // Grape_soda hides the normal room again immediately after its
            // 824-step transition; at 1704 it deliberately brings it back.
            if (isGrape && step == 824)
            {
                setAlpha(state, "fondo", 0);
                setAlpha(state, "alf", 0);
                setAlpha(state, "tableta", 0);
                setAlpha(state, "tele", 0);
            }
            if (isGrape && step == 1704)
            {
                setAlpha(state, "fondo", 1);
                setAlpha(state, "alf", 1);
                setAlpha(state, "tableta", 1);
                setAlpha(state, "tele", 1);
            }
        }

        // aqui_estoy: reproduce the background changes from the original
        // onStepHit script. Character swaps and camera tweens remain separate.
        if (stage == "aqui_estoy")
        {
            switch (step)
            {
                case 1:
                    setAlpha(state, "fondo1", 0.2);
                case 203, 676:
                    setVisible(state, "fondo2", true);
                    setVisible(state, "fondo1", false);
                case 335:
                    setVisible(state, "habitacionDado", true);
                    setVisible(state, "fondo2", false);
                case 473:
                    setVisible(state, "habitacionNeonDado", true);
                    setVisible(state, "habitacionDado", false);
                case 608:
                    setVisible(state, "fondo1", true);
                    setVisible(state, "habitacionNeonDado", false);
                case 878:
                    setVisible(state, "fondo1", true);
                    setVisible(state, "fondo2", false);
                case 1990:
                    setAlpha(state, "fondo1", 0);
                default:
            }
        }

        // Mar: show/hide the foreground rock and map exactly where the Lua did.
        if (stage == "Mar")
        {
            switch (step)
            {
                case 401:
                    setVisible(state, "Piedra", false);
                case 561:
                    setAlpha(state, "mapa", 0.7);
                case 608:
                    setAlpha(state, "mapa", 0);
                case 1088:
                    setVisible(state, "Piedra", true);
                default:
            }
        }
    }

    static function setAlpha(state:PlayState, name:String, value:Float):Void
    {
        var object:Dynamic = state.getLuaObject(name);
        if (object != null) Reflect.setProperty(object, "alpha", value);
    }

    static function setVisible(state:PlayState, name:String, value:Bool):Void
    {
        var object:Dynamic = state.getLuaObject(name);
        if (object != null) Reflect.setProperty(object, "visible", value);
    }
}
