# Offline wheel staging

Target: CPython 3.12, Linux x86_64, glibc 2.38. Resolve on a compatible manylinux builder or use
prebuilt wheels. Do not build from source in RFAST.

Required CairoSVG chain: `CairoSVG==2.8.2`, `cairocffi`, `tinycss2`, `cssselect2`,
`webencodings`. Keep all transitive dependencies in the wheel directory. Extension wheels must
match CPython 3.12 / x86_64 and manylinux_2_28 or older compatible tags.

Optional entries in `extras.txt` must not be imported by core render code unless installed.
`render-pptx` is intentionally omitted: the Linux target cannot provide Windows PowerPoint
automation, so it does not solve the rendering gap.

Record filename, version, source URL, wheel tags, bytes and SHA-256 in parent
`MANIFEST.sha256`. Append real hashes only after obtaining the files; never guess.
