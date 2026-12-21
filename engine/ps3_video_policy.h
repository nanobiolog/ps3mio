// Check the actual video track before allocating a PS3 decoder. Scope-cropped
// 1080p encodes often have 1920 columns and fewer than 1080 visible lines.
static const char *
stremio_video_check(const AVCodecParameters *par, AVRational fps)
{
  if (par->codec_id != AV_CODEC_ID_H264)
    return "This stream is not H.264 / AVC. Choose another 1080p source.";
  if (par->width <= 0 || par->width > 1920 || par->height > 1088 ||
      par->height <= 720 || (par->width != 1920 && par->height < 1080))
    return "This video is outside the 1080p filter.";
  if (par->field_order != AV_FIELD_UNKNOWN && par->field_order != AV_FIELD_PROGRESSIVE)
    return "Interlaced video. Choose progressive 1080p.";
  if (par->level > 42 || par->bits_per_raw_sample > 8 ||
      (par->profile >= AV_PROFILE_H264_HIGH_10 &&
       par->profile != AV_PROFILE_H264_CONSTRAINED_BASELINE))
    return "Choose 8-bit H.264 up to level 4.2.";
  if (fps.den > 0 && fps.num > 30LL * fps.den)
    return "Choose a 1080p stream at 30 fps or less.";
  return NULL;
}
