images_dir = img
images = $(wildcard $(images_dir)/*)

slides.pdf: main.md $(images)
	pandoc \
		--to beamer \
		--slide-level 2 \
		--resource-path "$(images_dir)/" \
		--output "$@" \
		"$<" \
	;

clean:
	@-rm -v slides.pdf
