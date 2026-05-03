images_dir = img
images = $(wildcard $(images_dir)/*)
scripts = $(wildcard scripts/*)

slides.pdf: main.md $(images) $(scripts) include-code-files.lua
	pandoc \
		--to beamer \
		--slide-level 2 \
		--resource-path "$(images_dir)/" \
		--lua-filter='include-code-files.lua' \
		--output "$@" \
		"$<" \
	;

clean:
	@-rm -v slides.pdf
