# -*- coding: utf-8 -*-
"""siglip-so400m-patch14-384 零样本图像分类 WebUI 演示（不加载真实模型权重）。"""
from __future__ import annotations

import gradio as gr


def fake_load_model():
    """模拟加载模型，实际不下载权重，仅用于界面演示。"""
    return "模型状态：siglip-so400m-patch14-384 已就绪（演示模式，未加载真实权重）"


def fake_zero_shot_classify(image, candidate_labels: str) -> str:
    """模拟零样本图像分类并返回可视化描述。"""
    if image is None:
        return "请上传一张图片。"
    
    labels_raw = [s.strip() for s in (candidate_labels or "").strip().split(",") if s.strip()]
    if not labels_raw:
        return "请输入至少一个候选标签，用逗号分隔（例如：playing music, playing sports）。"
    
    k = min(len(labels_raw), 10)
    lines = [
        "[演示] 已对图像进行零样本分类（未加载真实模型）。",
        f"图像尺寸：{image.size if hasattr(image, 'size') else '已接收'}",
        "",
        f"与 {k} 个候选标签的匹配度示例（占位）：",
    ]
    for i in range(k):
        label = labels_raw[i]
        prob = 0.9 - (i % 10) * 0.08
        lines.append(f"  {i+1}. {label[:50]}{'...' if len(label) > 50 else ''} -> {prob:.2%}")
    
    lines.append("\n加载真实 siglip-so400m-patch14-384 后，将在此显示实际分类概率。")
    return "\n".join(lines)


def build_ui():
    with gr.Blocks(title="siglip-so400m-patch14-384 Zero-Shot Image Classification WebUI") as demo:
        gr.Markdown("## siglip-so400m-patch14-384 零样本图像分类 · WebUI 演示")
        gr.Markdown(
            "本界面以交互方式展示 siglip-so400m-patch14-384 模型的典型使用流程，"
            "包括模型加载状态与零样本图像分类结果展示。"
        )

        with gr.Row():
            load_btn = gr.Button("加载模型（演示）", variant="primary")
            status_box = gr.Textbox(label="模型状态", value="尚未加载", interactive=False)
        load_btn.click(fn=fake_load_model, outputs=status_box)

        with gr.Tabs():
            with gr.Tab("零样本图像分类"):
                gr.Markdown(
                    "在下方上传图片并输入候选标签（用逗号分隔），模型将计算图像与各标签的匹配概率。"
                )
                image_inp = gr.Image(label="上传图片", type="pil")
                labels_inp = gr.Textbox(
                    label="候选标签（用逗号分隔）",
                    placeholder="例如：playing music, playing sports, a photo of 2 cats",
                    lines=2,
                )
                out = gr.Textbox(label="分类结果说明", lines=12, interactive=False)
                run_btn = gr.Button("进行分类（演示）")
                run_btn.click(
                    fn=fake_zero_shot_classify,
                    inputs=[image_inp, labels_inp],
                    outputs=out,
                )

        gr.Markdown(
            "--- \n*说明：当前为轻量级演示界面，未实际下载与加载 siglip-so400m-patch14-384 模型参数。*"
        )

    return demo


def main():
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=8760, share=False)


if __name__ == "__main__":
    main()
