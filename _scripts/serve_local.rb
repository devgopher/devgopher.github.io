#!/usr/bin/env ruby
# Local preview helper for Ruby 3.4+/4.x (Liquid still calls Object#tainted?).
require_relative "../_plugins/ruby34_taint_compat"

ARGV.replace(
  [
    "serve",
    "--host", "127.0.0.1",
    "--port", "4173",
    "--source", File.expand_path("..", __dir__),
    "--destination", File.expand_path("../_site", __dir__),
  ]
)

load Gem.activate_bin_path("jekyll", "jekyll")
