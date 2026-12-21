"""Guard PS3 playback before allocating a decoder or falling back to software."""
from pathlib import Path


def apply(root):
    root = Path(root)

    def patch(path, marker, replacement):
        p = root / path
        text = p.read_text()
        if text.count(marker) != 1:
            raise SystemExit('Unexpected PS3 engine source at ' + path + ' near ' + marker)
        p.write_text(text.replace(marker, replacement))

    patch('src/config.h', '#define APPID "HTSS00004"', '#define APPID "PS3M00001"')
    patch('src/config.h', '#define APPNAMEUSER "Movian Next"', '#define APPNAMEUSER "Stremio"')
    fa = 'src/fileaccess/fa_video.c'
    policy = Path(__file__).with_name('ps3_video_policy.h').read_text()
    marker = 'static event_t *\nvideo_player_loop('
    patch(fa, marker, policy + '\n' + marker)
    patch(fa, '  int unsupported_video_codec_id = 0;', '''  int unsupported_video_codec_id = 0;
  const char *blocked = NULL;''')
    patch(fa, '      mcp.width = par->width;', '''      const char *reason = stremio_video_check(par, st->avg_frame_rate);
      if (reason != NULL || (st->disposition & AV_DISPOSITION_ATTACHED_PIC)) {
        if (reason) blocked = reason;
        avcodec_free_context(&ctx);
        continue;
      }
      mcp.width = par->width;''')
    marker = '    snprintf(errbuf, errlen, "Unable to play: Unsupported video format (%s)", cname);\n    TRACE(TRACE_ERROR, "Video", "No video decoder'
    patch(fa, marker, '''    if (blocked) snprintf(errbuf, errlen, "%s", blocked);
    else snprintf(errbuf, errlen, "PS3 decoder unavailable for %s. Try another source.", cname);
    TRACE(TRACE_ERROR, "Video", "No video decoder''')
    # Cell rejected the H.264 stream. Don't open a CPU decoder under memory pressure.
    marker = '  const AVCodec *codec = avcodec_find_decoder(cw->codec_id);'
    patch('src/libav.c', marker, '''  if (cw->codec_id == AV_CODEC_ID_H264 || cw->codec_id == AV_CODEC_ID_HEVC)
    return 1;
''' + marker)
    patch('src/arch/ps3/ps3_vdec.c', 'panic("Cell video decoder lockup");', '''/* The decoder still owns the AU. Never free it under DMA. */
        hts_mutex_unlock(&vdd->mtx);
        TRACE(TRACE_ERROR, "VDEC", "Cell decoder timeout, returning to XMB");
        exit(1);''')
    patch('src/video/video_settings.c', 'SETTING_VALUE(48)', 'SETTING_VALUE(12)')
    patch('src/arch/ps3/ps3_main.c', 'gconf.max_video_buffer_size = 64;', 'gconf.max_video_buffer_size = 16;')
    patch('src/media/media.c', 'mp->mp_buffer_limit = video_settings.video_buffer_size * 1024 * 1024;',
          'mp->mp_buffer_limit = (video_settings.video_buffer_size > 16 ? 16 : video_settings.video_buffer_size) * 1024 * 1024;')
    # Preload last at priority zero, ahead of the system fonts and Arabic fallback.
    patch('src/arch/ps3/ps3_main.c', '  preload_fonts();', '''  preload_fonts();
  freetype_load_default_font("bundle://glwskins/flat/fonts/RobotoCondensed-Regular.ttf", 0);''')
