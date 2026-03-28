# Mostrar contactos
print("\n📋 Lista de contactos:")
for nombre, telefono in contactos.items():
    print(nombre, "→", telefono)

# Buscar un contacto
buscar = input("\nIngrese el nombre a buscar: ")

if buscar in contactos:
    print("📞 Teléfono:", contactos[buscar])
else:
    print("❌ Contacto no encontrado")

# Eliminar contacto
eliminar = input("\nIngrese el nombre a eliminar: ")

if eliminar in contactos:
    del contactos[eliminar]
    print("✅ Contacto eliminado")
else:
    print("❌ No existe ese contacto")

# Mostrar lista final
print("\n📋 Contactos actualizados:")
for nombre, telefono in contactos.items():
    print(nombre, "→", telefono)