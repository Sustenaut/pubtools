Feature: Which crate and version a release tag builds
  A release tagged CRATE-VERSION builds that crate's binaries, but only for a crate
  tools.json lists. Any other tag builds nothing.

  Scenario: A listed crate's tag plans its binaries for each target
    When the build plans the tag "cargo-vet-0.10.5"
    Then it builds "cargo-vet" version "0.10.5", binaries "cargo-vet", for "x86_64-unknown-linux-musl"

  Scenario Outline: Any other tag builds nothing: <why>
    When the build plans the tag "<tag>"
    Then it builds nothing

    Examples:
      | why                      | tag               |
      | a crate it doesn't list  | cargo-deny-0.22.3 |
      | no version               | cargo-vet-latest  |
      | an empty version         | cargo-vet-        |
      | a package's version tag  | v0.10.5           |
      | two parts                | cargo-vet-0.10    |
