# Comparación de Servicios AWS: EC2, Lambda y Elastic Beanstalk

## Tabla Comparativa

| Criterio | EC2 (Elastic Compute Cloud) | Lambda | Elastic Beanstalk |
|----------|----------------------------|--------|-------------------|
| **Tipo de Servicio** | Infraestructura como Servicio (IaaS) | Función como Servicio (FaaS) | Plataforma como Servicio (PaaS) |
| **Modelo de Ejecución** | Servidores virtuales persistentes | Ejecución basada en eventos, sin servidor | Gestión automática de infraestructura con EC2 subyacente |
| **Escalabilidad** | Manual o con Auto Scaling (requiere configuración) | Automática e instantánea | Automática (gestiona Auto Scaling por ti) |
| **Modelo de Costos** | Pago por hora o segundo de instancia activa | Pago por número de invocaciones y tiempo de ejecución (ms) | Pago por recursos subyacentes (EC2, S3, etc.) sin cargo adicional |
| **Costo Inicial** | Medio-Alto (instancia siempre corriendo) | Muy bajo (capa gratuita generosa) | Medio (similar a EC2) |
| **Control del Sistema** | Control total (SO, configuraciones, red) | Sin acceso al SO (solo código) | Control medio (configuraciones de aplicación) |
| **Tiempo de Inicio** | Minutos para lanzar instancia | Milisegundos (arranque en frío) o instantáneo | Minutos para crear entorno |
| **Límite de Tiempo de Ejecución** | Ilimitado | Máximo 15 minutos por invocación | Ilimitado |
| **Persistencia** | Instancia siempre disponible | Solo durante ejecución | Instancia siempre disponible |
| **Casos de Uso Ideales** | - Aplicaciones 24/7<br>- Cargas predecibles<br>- Aplicaciones legacy<br>- Control total requerido<br>- Bases de datos | - Microservicios<br>- Procesamiento de eventos<br>- APIs con tráfico variable<br>- Tareas programadas<br>- Procesamiento de archivos | - Desarrollo rápido<br>- Aplicaciones web estándar<br>- Equipos que no quieren gestionar infraestructura |

## Análisis Detallado

### EC2 (Elastic Compute Cloud)

**Fortalezas:**
- Control completo sobre la configuración del servidor
- Flexibilidad total en software y configuraciones
- Ideal para aplicaciones que necesitan ejecutarse continuamente
- Soporta cualquier tipo de carga de trabajo
- Opciones de almacenamiento persistente incluidas

**Debilidades:**
- Requiere gestión manual (parches, actualizaciones, seguridad)
- Costo fijo incluso cuando no se está usando
- Necesita configuración de escalabilidad
- Mayor complejidad operacional
- Responsabilidad total de mantenimiento

**Cuándo usar EC2:**
- Aplicaciones que requieren ejecución continua
- Necesitas control total del entorno
- Cargas de trabajo predecibles
- Aplicaciones legacy que no se pueden modificar
- Requisitos específicos de hardware o red

**Ejemplo de costos:**
- t2.micro: ~$8.50/mes (750 horas gratis primer año)
- t2.medium: ~$33.87/mes
- Costos adicionales: almacenamiento, transferencia de datos

---

### Lambda

**Fortalezas:**
- Sin gestión de servidores
- Escalabilidad automática e ilimitada
- Pago solo por uso real (muy económico para cargas variables)
- Integración nativa con servicios AWS
- Alta disponibilidad incluida

**Debilidades:**
- Límite de 15 minutos por ejecución
- Arranque en frío puede causar latencia inicial
- Limitaciones de memoria (máximo 10GB)
- Depuración más compleja
- No adecuado para aplicaciones con estado

**Cuándo usar Lambda:**
- Procesamiento de eventos (S3, DynamoDB, API Gateway)
- APIs con tráfico impredecible o esporádico
- Tareas programadas (cron jobs)
- Procesamiento de archivos multimedia
- Backends de aplicaciones móviles

**Ejemplo de costos:**
- Capa gratuita: 1M solicitudes gratis/mes + 400,000 GB-segundos
- Después: $0.20 por 1M solicitudes
- $0.0000166667 por GB-segundo

---

### Elastic Beanstalk

**Fortalezas:**
- Deployment automático y simple
- Gestión automática de infraestructura (EC2, load balancers, auto scaling)
- Soporta múltiples lenguajes (Java, .NET, PHP, Node.js, Python, Ruby, Go)
- Monitoreo y logs incluidos
- Fácil rollback a versiones anteriores

**Debilidades:**
- Menos control que EC2 directo
- Puede ser costoso si no se optimiza
- Curva de aprendizaje para configuraciones avanzadas
- Limitado a las plataformas soportadas
- Algunos casos requieren EC2 directamente por mayor flexibilidad

**Cuándo usar Beanstalk:**
- Desarrollo y deployment rápido
- Aplicaciones web estándar
- Equipos pequeños sin DevOps dedicado
- Prototipado y MVPs
- Cuando no quieres gestionar infraestructura

**Ejemplo de costos:**
- Sin cargo por el servicio Beanstalk
- Pagas por recursos subyacentes (EC2, RDS, S3, etc.)
- Similar a costos de EC2 + servicios adicionales

---

## Matriz de Decisión

| Escenario | Servicio Recomendado | Razón |
|-----------|---------------------|-------|
| API con tráfico impredecible | Lambda | Costo eficiente, escala automáticamente |
| Servidor de base de datos | EC2 | Necesita ejecución continua y persistencia |
| Procesamiento de imágenes al subir a S3 | Lambda | Ideal para eventos y tareas cortas |
| Aplicación web empresarial 24/7 | Beanstalk o EC2 | Beanstalk si quieres simplicidad, EC2 si necesitas control |
| Microservicio con picos de tráfico | Lambda | Escala automáticamente y bajo costo |
| Aplicación legacy en Windows | EC2 | Control total del SO necesario |
| Startup con MVP web | Beanstalk | Deployment rápido, gestión simplificada |
| ETL que toma 2 horas | EC2 | Lambda tiene límite de 15 min |
| Backend móvil con usuarios variables | Lambda | Pago por uso, escala automática |
| Servidor de videojuegos multijugador | EC2 | Requiere conexiones persistentes |

---

## Facilidad de Uso

**De más fácil a más complejo:**

1. **Lambda** (más fácil para empezar)
   - Solo subes código
   - No necesitas gestionar infraestructura
   - Ideal para desarrolladores sin experiencia DevOps

2. **Elastic Beanstalk**
   - Deploy con pocos clics
   - Abstrae complejidad de infraestructura
   - Requiere entender conceptos de aplicaciones web

3. **EC2** (más complejo)
   - Requiere conocimientos de sistemas operativos
   - Necesitas configurar seguridad, red, escalado
   - Mayor responsabilidad operacional

---

## Conclusión

La elección entre EC2, Lambda y Elastic Beanstalk depende de:

- **Patrón de tráfico**: Variable → Lambda; Constante → EC2/Beanstalk
- **Duración de tareas**: <15 min → Lambda; Más tiempo → EC2/Beanstalk
- **Experiencia del equipo**: Principiante → Beanstalk/Lambda; Avanzado → EC2
- **Presupuesto**: Limitado con tráfico variable → Lambda
- **Control requerido**: Total → EC2; Ninguno → Lambda; Medio → Beanstalk
- **Velocidad de desarrollo**: Rápida → Beanstalk/Lambda; Personalizada → EC2

En la práctica, muchas arquitecturas modernas combinan estos servicios para aprovechar las fortalezas de cada uno.
