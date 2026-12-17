# Helper called by the COPR Custom source script.
# Copies the spec into outdir and downloads every Source from it.
.RECIPEPREFIX := >

SPEC_FILE := $(CURDIR)/aoc-tui.spec
outdir    ?= $(CURDIR)

.PHONY: sources
sources:
> cp -f $(SPEC_FILE) $(outdir)/
> spectool -g -C $(outdir) $(SPEC_FILE)
