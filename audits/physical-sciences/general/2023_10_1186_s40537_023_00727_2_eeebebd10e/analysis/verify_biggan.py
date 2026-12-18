# Numbers quoted in the survey's 'Generation of high-quality images' subsection:
#   SAGAN on ImageNet: IS 52.52, FID 18.65.
#   BigGAN at 128x128: IS 166.5, FID 7.4, presented as the trained model's score.
# Brock et al. (BigGAN paper, Table 2, ImageNet 128x128) report, by sampling setting:
#   BigGAN (non-deep), no truncation: IS 98.8, FID 8.7.
#   BigGAN-deep, no truncation: IS 124.5, FID 5.7.
#   BigGAN-deep, truncation set so IS matches validation data: IS 166.5, FID 7.4.
#   BigGAN (non-deep) at that validation-IS truncation setting: IS 166.3, FID 9.6.
sagan_is, sagan_fid = 52.52, 18.65
quoted_is, quoted_fid = 166.5, 7.4
biggan_plain_is, biggan_plain_fid = 98.8, 8.7
biggan_deep_is, biggan_deep_fid = 124.5, 5.7
plain_at_valid_is_fid = 9.6

print(f"Quoted pair: IS={quoted_is}, FID={quoted_fid}")
print(f"BigGAN-deep without truncation: IS={biggan_deep_is}, FID={biggan_deep_fid}")
print(f"Quoted IS minus BigGAN-deep no-truncation IS = {quoted_is - biggan_deep_is:.1f} ({(quoted_is-biggan_deep_is)/biggan_deep_is*100:.1f}% higher)")
print(f"Quoted FID minus BigGAN-deep no-truncation FID = {quoted_fid - biggan_deep_fid:.1f} (higher/worse FID)")
print(f"Quoted IS minus plain BigGAN no-truncation IS = {quoted_is - biggan_plain_is:.1f} ({(quoted_is-biggan_plain_is)/biggan_plain_is*100:.1f}% higher)")
print(f"Plain BigGAN FID at validation-IS truncation setting = {plain_at_valid_is_fid} (not {quoted_fid})")
print(f"IS ratio quoted vs SAGAN = {quoted_is/sagan_is:.3f}")
print(f"IS ratio BigGAN-deep no-truncation vs SAGAN = {biggan_deep_is/sagan_is:.3f}")
print("Even without truncation, BigGAN-deep beats SAGAN on both metrics:", biggan_deep_is > sagan_is and biggan_deep_fid < sagan_fid)
