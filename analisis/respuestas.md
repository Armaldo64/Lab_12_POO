# Bitácora del laboratorio

1. ¿Qué breakpoint colocaste y qué valores de `cantidad` y `_stock` observaste?
2. ¿Cuál era la condición defectuosa de `inventario_con_error.py`? ¿Por qué permitía un stock negativo?
3. ¿Cómo comprobaste que tu corrección funciona, incluido el caso límite de vender exactamente el stock?
4. Describe una prueba pytest que falló, qué significó y cómo la resolviste.
5. ¿Qué hace `from producto import Producto` y desde qué carpeta ejecutaste el programa?

1. Coloqué breakpoint() dentro de Articulo.vender(cantidad) justo en el condicional if, y con Articulo('Sensor', 3) y la llamada articulo.vender(5), p cantidad mostró 5 y p self._stock mostró 3.

2. La condición defectuosa era if cantidad > 0 and cantidad >= self._stock:; esta causa un stock negativo porque cantidad >= self._stock requería que lo solicitado fuera mayor o igual al stock disponible en vez de menor o igual. Al pedir 5 unidades con stock 3, la condición evaluaba True y restaba 5 a 3, dejando _stock en -2.

3. Corregí la condición a if cantidad > 0 and cantidad <= self._stock: y ahora vender más del stock devuelve False y mantiene el stock sin cambios; con stock 0 se rechaza la venta; y en el caso límite de vender exactamente el stock, devuelve True y deja _stock en 0.

4. Una prueba falló porque Python no encontraba el módulo por ejecutarse fuera de la carpeta del laboratorio. Lo resolví corriendo pytest desde la carpeta del laboratorio hasta que todas pasaron.

5. Importa únicamente la clase Producto desde el archivo producto.py hacia el espacio de nombres del archivo actual para poder validar o crear una instancia. la ejecuté desde la carpeta del laboratorio donde están producto.py, pedido.py, main.py y test_pedido.py, para que Python encuentre los módulos locales al correr main.py