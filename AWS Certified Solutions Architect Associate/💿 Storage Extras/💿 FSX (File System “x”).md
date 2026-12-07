> 💡 Concepto: El RDS de los files systems, es un File System super optimizado y gestionado por AWS para facilitarte el despliegue de tu app en la nube.

- 🌍 **Tipos (types):**
	- [ ] 🪟 **Windows File Server -** Permite utilizar el sistema de archivos de windows, permitiendo de esta forma, que puedas usar NTFS y SMB, Microsoft Distributed File System y permite 10s de GB/s, millones de IOPS y 100s PB de data (A pesar de ser windows, puede ser montado en un instancia EC2 de Linux).
	- [ ] 🚄 **FSx for Lustre -** De la combinación de Linux y cluster (Lustre), es un FS de alto rendimiento basado en el file system de Linux, es muy rápido y permite realizar hasta TB/s, millones de IOPS, latencia sub-ms. Perfecto para procesamiento de videos, modelado financiero, etc.
	- [ ] 🃏 **FSx for NetApp ONTAP -** Es un poliglota, habla Linux, Windows, MacOs, VMware Cloud on AWS, Amazon EC2, ECS, EKS, etc. Entiende de NFS, SMB e iSCSI protocol. Y como buen traductor permite a los distintos FS comunicarse entre sí.
	- [ ] 🏍️ **FSx for OpenZFS -** El soporte para el FS OpenZFS y dándonos la velocidad de arriba de 1,000,000 IOPS con menos de 0.5 ms de latencia, pero OJO: solo habla NFS (no SMB ni iSCSI como **FSx for NetApp ONTAP**), con snapshots, compresión y clonado instantáneo
- 🔑 **Keywords (Gatillos)**
	- [ ] **File System (FS) -** Es tu secretario personal, permite alojar carpetas que contengan archivos u otras carpetas. (ext4, NTFS, FAT, etc.) dentro de tu memoria física.
	- [ ] **IOPS -** Operaciones de entrada y salida.
	- [ ] **Deployment options -** Existen dos tipos de deploy disponibles (en **FSx for Lustre**):
		- Scratch File System: Es de almacenamiento temporal, es decir que la data no se replica, si el sistema falla adios información, sin embargo es rapidísimo, tiene burst de hasta 6 veces su baseline (200MBps por TiB).
		- Persistent File System: Para largo plazo: la data se replica dentro de la misma AZ y si falla un server se reemplaza en minutos.
	- [ ] **Single-AZ vs Multi-AZ (FSx for Windows) -** Multi-AZ tiene un file server en standby en otra AZ con **failover automático** (normalmente <30 s). Single-AZ, en una falla, tarda ~30 min en recuperarse.

☠️ La Trampa (Exam Hint):

- **Microsoft File Server -** Las opciones de almacenamiento para este FS (File System) son: SSD (rápido y potente pero costoso) buena opción para bases de datos, data analytics, etc. O HDD (lento pero más económico) perfecto para home directory, etc.
- **FSx for lustre -** Las opciones al igual que windows son SSD o HDD (y ahora también Intelligent-Tiering), además permite leer buckets S3 como FS y escribir el output de la computación de regreso.
- **FSX for NetApp ONTAP -** Tiene auto-escalado en su almacenamiento, snapshot replicas de bajo costo y se puede clonar el FS para pruebas

---
🔗 **Fuentes**
- [Amazon FSx for Windows File Server features](https://aws.amazon.com/fsx/windows/features/)
- [Amazon FSx for Lustre features](https://aws.amazon.com/fsx/lustre/features/)
- [Deployment and storage class options for FSx for Lustre file systems](https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html)
- [Amazon FSx for NetApp ONTAP features](https://aws.amazon.com/fsx/netapp-ontap/features/)
- [Amazon FSx for OpenZFS features](https://aws.amazon.com/fsx/openzfs/features/)
- [Availability and durability: Single-AZ and Multi-AZ file systems](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html)
