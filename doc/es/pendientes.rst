Revisiones pendientes del modelo 347
====================================

Revisar las facturas mixtas
---------------------------

Una factura puede reunir una operación declarable en el 347 y otra que ya se
ha comunicado en una declaración obligatoria, como el modelo 349. Si ambas
declaraciones exigen información coincidente, la operación ya comunicada
queda excluida. El importe declarable cuenta para el límite anual de
3.005,06 € con ese tercero, calculado por separado para compras y ventas.
Véanse los apartados 1 y 2.i del `artículo 33 del RGAT`_.

En Tryton, un solo impuesto con ``exclude_invoice`` hace que la factura se
marque como «Dejar en blanco». Al calcular el 347, el módulo vuelve a
descartar la factura completa si encuentra ese impuesto, incluso si tiene
asignada una clave de compra o de venta.

* **Venta con una entrega intracomunitaria.** En una misma factura, un
  cliente compra mercancía por 2.000 € que se envía a Francia y se declara
  en el 349. Otra partida permanece en España y se factura por 3.000 € más
  630 € de IVA. El 347 debe recoger 3.630 € en la clave B (ventas). Con la
  exclusión actual se pierden también esos 3.630 €.
* **Compra con una retención.** Un proveedor factura 3.000 € de mercancía y
  1.000 € de honorarios profesionales independientes, ambos con IVA al 21 %.
  Los honorarios llevan retención y ya se han informado en el modelo 190.
  En la clave A (compras) deben entrar los 3.630 € de la mercancía con su
  IVA. Incluir la factura e ignorar solo el impuesto de retención daría
  4.840 € porque el IVA de ambas líneas está agrupado y su base incluye
  también los honorarios.

**Queda por revisar** si basta con ignorar el impuesto intracomunitario en
el primer caso y cómo excluir la base y el IVA de los honorarios en el
segundo. Comprobar ambos importes al recalcular el informe, también cuando
la factura ya esté contabilizada con la clave «Dejar en blanco». Una
factura compuesta íntegramente por operaciones excluidas debe seguir fuera
del 347.

Revisar el depósito distinto del aduanero
-----------------------------------------

Cuando una operación está exenta de IVA porque los bienes están vinculados
a este régimen o van a vincularse a él, el 347 exige declararla por separado
de las operaciones ordinarias con el mismo tercero. Esa operación lleva una
«X» en la posición 283 del registro del declarado. Véanse el
`artículo 34.1.l del RGAT`_ y el `diseño del registro del modelo 347`_.

Las cuatro plantillas «IVA Exento Art 24-1» de compras y ventas ya incluyen
la base en el informe. Estas plantillas cubren también otras exenciones,
como las entregas de bienes vinculados a una zona franca. La causa concreta
de la exención determina si procede la marca. Véase el
`artículo 24.Uno de la Ley del IVA`_.

Tryton agrupa los importes por NIF, clave de operación e inversión del
sujeto pasivo. La casilla «Operaciones con bienes vinculados» se rellena
en el registro que resulta de esa agrupación.

**Ejemplo.** En un mismo trimestre se facturan al mismo cliente una venta
ordinaria de 4.840 € con IVA incluido y una venta de 6.000 € exenta por
este régimen. El cálculo automático agrupa ambas en un registro de
10.840 €. Marcar ese registro a mano atribuiría también al depósito los
4.840 € de la venta ordinaria. En el fichero deben figurar dos registros
con el mismo NIF y la misma clave B.

=======================  =======  ============
Operación                Importe  Posición 283
=======================  =======  ============
Venta ordinaria          4.840 €  En blanco
Venta en depósito        6.000 €  X
=======================  =======  ============

**Queda por revisar** qué dato de la operación permite identificar el
régimen antes de agrupar los importes por tercero. La comprobación en el
fichero debe reproducir los dos registros del ejemplo y dejar en blanco la
posición 283 en una venta exenta por zona franca.

.. _artículo 33 del RGAT: https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984#a33
.. _artículo 34.1.l del RGAT: https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984#a34
.. _artículo 24.Uno de la Ley del IVA: https://www.boe.es/buscar/act.php?id=BOE-A-1992-28740#a24
.. _diseño del registro del modelo 347: https://www.boe.es/buscar/act.php?id=BOE-A-2008-16973
