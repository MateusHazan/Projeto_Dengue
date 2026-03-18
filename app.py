if uploaded_file:
    # 1. Carregar a imagem usando PIL (garante cores RGB corretas desde o início)
    image = Image.open(uploaded_file).convert("RGB")
    
    # Converte para array para processar se necessário, mas o YOLO aceita PIL
    img_array = np.array(image)

    st.image(image, caption="Imagem enviada", use_container_width=True)

    if st.button("🔍 Detectar focos"):
        with st.spinner("Analisando imagem..."):
            # 2. Executa a detecção
            # Subimos a confiança (conf) para ser mais rigoroso e ignorar o telhado
            results = modelo.predict(
                source=image, 
                conf=0.5,  
                iou=0.3,    
                save=False
            )

            r = results[0]

            # 3. Filtro de Área (Minimalismo)
            caixas_filtradas = []
            for box in r.boxes:
                w = float(box.xywh[0][2])
                h = float(box.xywh[0][3])
                # Só aceita se a área for significativa (ajuste conforme o tamanho da piscina)
                if (w * h) > 1500: 
                    caixas_filtradas.append(box)
            
            r.boxes = caixas_filtradas

            # 4. Renderização Minimalista (sem textos, apenas o quadro)
            # Como a fonte é PIL RGB, o plot não sairá azulado
            imagem_resultado = r.plot(labels=False, conf=False)

            st.image(
                imagem_resultado,
                caption=f"Focos detectados: {len(caixas_filtradas)}",
                use_container_width=True
            )

            if len(caixas_filtradas) == 0:
                st.success("Nenhum foco relevante detectado 👍")
            else:
                st.warning(f"{len(caixas_filtradas)} possíveis focos detectados ⚠️")
