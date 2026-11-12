# Jekyll 3.9 / Liquid 4 call Object#tainted?, removed in Ruby 3.2+.
# Local preview on Ruby 3.4+/4.x needs this shim. GitHub Pages safe mode
# ignores custom plugins and still runs an older Ruby.
unless Object.method_defined?(:tainted?)
  class Object
    def tainted?
      false
    end

    def taint
      self
    end

    def untaint
      self
    end
  end
end
