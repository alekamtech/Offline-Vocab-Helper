import argostranslate.package
argostranslate.package.update_package_index()
pkg = next(filter(lambda x: x.from_code == "en" and x.to_code == "ar", argostranslate.package.get_available_packages()))
argostranslate.package.install_from_path(pkg.download())
print("Setup complete!")
